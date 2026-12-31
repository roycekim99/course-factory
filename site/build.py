#!/usr/bin/env python3
"""Build the site from site/content and the style tokens in styles/, then check every internal link.

Each preset page introduces one example course. The course itself is the Markdown in examples/<name>/, turned
into a course site in dist/<name>/ by the render step, and its "How it was built" panel is read from the same folder.
<name> is the page's file name: a style preset's own name, or a further example such as sailing that borrows a preset.

usage: python3 site/build.py [--out DIR]   (default: site/dist)

The pages use shared layout rules and carry their own preset tokens as CSS variables.
"""
import argparse
import html
import importlib.util
import posixpath
import re
import shutil
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "site" / "content"
STYLES = ROOT / "styles"
SITE = ROOT / "site"
EXAMPLES = ROOT / "examples"
RENDER = ROOT / "render"


def load_render_step():
    sys.path.insert(0, str(RENDER))  # render/build.py imports markdown_course from its own folder
    spec = importlib.util.spec_from_file_location("course_render", RENDER / "build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


course_render = load_render_step()
markdown_course = course_render.markdown_course

PAGE = """<!doctype html>
<html lang="en" data-preset="{preset}" data-density="{density}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="shared.css">
{stylesheet}
{fonts}
<style>
:root {{ {light} }}
@media (prefers-color-scheme: dark) {{ :root {{ {dark} }} }}
</style>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="frame">
  <nav class="site-nav" aria-label="Main navigation">
    <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true"></span>Course factory</a>
    <div class="nav-links">
      <a href="{home}#examples">Course examples</a>
      <a href="{home}#install">Install</a>
    </div>
  </nav>
</header>
<main class="frame" id="main" tabindex="-1">
{body}
</main>
<footer class="frame site-footer">
  <span>Course factory</span>
  <a href="{home}#install">Install the skills</a>
</footer>
</body>
</html>
"""


def read_tokens(name):
    """The preset files are two levels of `key: "value"`, so no YAML library is needed."""
    path = STYLES / "default.yaml" if name == "default" else STYLES / "presets" / f"{name}.yaml"
    tokens, group = {}, ""
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r'( *)([\w-]+):\s*"?([^"]*?)"?\s*(?:\s# .*)?$', line)
        if not match:
            continue
        indent, key, value = match.groups()
        if indent:
            tokens[f"{group}.{key}"] = value
        else:
            group, tokens[key] = key, value
    return tokens


def read_content(path):
    head, _, body = path.read_text(encoding="utf-8").partition("\n\n")
    meta = dict(line.split(": ", 1) for line in head.splitlines())
    return meta, body.strip()


def install_blocks():
    """The commands under "## Install" in the README, so the site cannot drift from it."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("\n## Install\n", 1)[1].split("\n## ", 1)[0]
    blocks = re.findall(r"```bash\n(.*?)```", section, re.S)
    if not blocks:
        raise SystemExit("README.md: no install commands under '## Install'")
    return blocks


def font_link(families):
    query = urlencode([("family", family) for family in sorted(set(families))]
                      + [("display", "swap")])
    return f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{html.escape(query)}">'


def heading_family(tokens):
    heading = tokens["type.heading"]
    return f"{heading}:wght@400..800" if heading == tokens["type.body"] else f"{heading}:wght@700"


def artwork(name, css_class, sizes, *, eager=False):
    if not (SITE / "art" / f"{name}-390.webp").is_file():
        return ""  # no cover art yet: the card shows its plain surface
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{css_class}" src="art/{name}-390.webp" '
            f'srcset="art/{name}-390.webp 390w, art/{name}-1280.webp 1280w" '
            f'sizes="{sizes}" width="390" height="260" alt="" {loading}>')


def render(meta, body):
    style = meta["style"]
    is_home = style == "default"
    tokens = read_tokens(style)

    def variables(mode):
        pairs = [(k.split(".")[1], v) for k, v in tokens.items() if k.startswith(mode + ".")]
        if mode == "light":
            pairs += [(f"font-{k.split('.')[1]}", f'"{v}"') for k, v in tokens.items() if k.startswith("type.")]
        return " ".join(f"--{k}: {v};" for k, v in pairs)

    title = html.escape(meta["title"])
    description = html.escape(meta.get(
        "intro", "Five open-source skills for building a hands-on course with an AI coding agent."
    ))
    fonts = font_link([f'{tokens["type.body"]}:wght@400..800',
                       heading_family(tokens), tokens["type.code"]])
    if is_home:
        stylesheet = '<link rel="stylesheet" href="home.css">'
    else:
        stylesheet = '<link rel="stylesheet" href="chapter.css">'
        cover = artwork(meta["name"], "cover-art", "(max-width: 48rem) calc(100vw - 48px), 600px", eager=True)
        field = html.escape(meta["field"])
        body = f"""<article class="chapter">
<nav class="chapter-path" aria-label="Chapter location">
  <a href="index.html#examples">Back to course examples</a><span aria-hidden="true">/</span><span>{field}</span>
</nav>
<header class="cover chapter-cover">
  <div class="cover-copy">
    <h1>{title}</h1>
    <p>{description}</p>
  </div>
  {cover}
</header>
{body}
</article>"""
    return PAGE.format(preset=style, density=tokens["density"], title=title, fonts=fonts,
                       light=variables("light"), dark=variables("dark"), body=body,
                       description=description, stylesheet=stylesheet,
                       home="" if is_home else "index.html")


def course_panel(name):
    """The chapter list and the "How it was built" panel of one example course."""
    folder = EXAMPLES / name

    def sections(filename):
        return dict(markdown_course.split((folder / filename).read_text(encoding="utf-8").splitlines())[2])

    readme, built = sections("README.md"), sections("how-it-was-built.md")
    md = markdown_course.Markdown(folder, {})
    rows = markdown_course.read_chapters(folder, markdown_course.table(readme["Table of contents"]))
    chapters = "\n".join(
        f'<li><a href="{name}/chapter-{c["num"]}.html">{html.escape(c["title"])}</a>'
        f'<span>{html.escape(c["build"])}</span></li>' for c in rows)
    sources = md.blocks(readme["Sources"])
    count = len(set(re.findall(r'href="(https?://[^"]+)"', sources)))
    notes = "\n".join(
        f"<details>\n<summary>{title}</summary>\n{md.blocks(built[title])}\n</details>"
        for title in ("Setup answers", "Research notes", "Pilot review"))
    return f"""<section class="course-outline" aria-labelledby="outline">
  <h2 id="outline">The course</h2>
  <ol>
{chapters}
  </ol>
  <a class="button" href="{name}/index.html">Open the course</a>
</section>
<section class="quiz built" aria-labelledby="built">
  <h2 id="built">How it was built</h2>
  <p>An AI coding agent ran the course factory skills on this topic. It read {count} sources before and while writing, and they are listed here.</p>
{notes}
<details>
<summary>Sources read ({count})</summary>
{sources}
</details>
</section>"""


def showcase_card(meta):
    name = meta["name"]
    title, field = (html.escape(meta[key]) for key in ("title", "field"))
    thumb = (f'<img src="art/{name}-390.webp" width="390" height="260" alt="" loading="lazy" decoding="async">'
             if (SITE / "art" / f"{name}-390.webp").is_file() else "")
    return f"""<li><a class="preset-card" href="{name}.html">
  <span class="preset-art">{thumb}</span>
  <span class="preset-field">{field}</span>
  <span class="preset-title">{title}<span class="preset-arrow" aria-hidden="true">↗</span></span>
</a></li>"""


def build(out):
    presets = sorted(p.stem for p in (STYLES / "presets").glob("*.yaml"))
    written = sorted(p.stem for p in (CONTENT / "presets").glob("*.html"))
    if not set(presets) <= set(written):
        raise SystemExit(f"each preset needs a content file: presets {presets}, content {written}")

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    for filename in ("shared.css", "chapter.css", "home.css"):
        shutil.copyfile(SITE / filename, out / filename)
    shutil.copytree(SITE / "art", out / "art")
    examples = []
    for name in written:  # sorted, so the gallery order is stable
        meta, body = read_content(CONTENT / "presets" / f"{name}.html")
        if meta.get("draft") == "yes":  # an unfinished page is not published: not built, not linked
            continue
        # A preset's own page is named after it; any other example borrows one of the presets.
        if meta["style"] != name if name in presets else meta["style"] not in presets:
            raise SystemExit(f"{name}.html: wrong style '{meta['style']}'")
        meta["name"] = name
        body = "\n".join(part for part in (body, course_panel(name)) if part)
        (out / f"{name}.html").write_text(render(meta, body), encoding="utf-8")
        course_render.build(EXAMPLES / name, out / name,
                            back=("../index.html#examples", "Back to course examples"))
        examples.append(showcase_card(meta))

    meta, body = read_content(CONTENT / "home.html")
    blocks = install_blocks()
    commands = [line.split(" #", 1)[0].rstrip() for line in blocks[0].splitlines()
                if "--dry-run" not in line]
    quickstart = html.escape("\n".join(commands))
    install_steps = "\n".join(f"<pre><code>{html.escape(block.rstrip())}</code></pre>" for block in blocks)
    body = body.replace("<!-- quickstart -->", f"<pre><code>{quickstart}</code></pre>")
    body = body.replace("<!-- install -->", install_steps)
    body = body.replace("<!-- examples -->", "\n".join(examples))
    body = body.replace("<!-- home art -->", artwork(
        "home", "cover-art", "(max-width: 48rem) calc(100vw - 48px), 560px", eager=True))
    body = body.replace("<!-- workflow art -->", artwork(
        "workflow", "workflow-art", "(max-width: 48rem) calc(100vw - 32px), 510px"))
    (out / "index.html").write_text(render(meta, body), encoding="utf-8")


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.ids = [], set()
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value:
                self.links.append(value)
            elif key == "srcset" and tag == "img" and value:
                self.links.extend(candidate.split()[0] for candidate in value.split(",") if candidate.strip())
            elif key == "id":
                self.ids.add(value)


def broken_links(out):
    """Internal links only. Outside addresses are not fetched, so the result never depends on the network."""
    pages = {p.relative_to(out).as_posix(): Page(p.read_text(encoding="utf-8")) for p in out.rglob("*.html")}
    broken = []
    for name, page in pages.items():
        for link in page.links:
            if re.match(r"[a-z]+:", link):
                continue
            target, _, anchor = link.partition("#")
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), target)) if target else name
            if not (out / target).is_file() or (anchor and anchor not in getattr(pages.get(target), "ids", ())):
                broken.append(f"{name}: broken link {link}")
    return broken


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "site" / "dist")
    out = parser.parse_args().out.resolve()
    # The build empties its output folder, so it must never be a folder that holds the sources.
    source_dirs = (CONTENT, STYLES, SITE / "art", EXAMPLES, RENDER)
    if out in (ROOT, SITE, *ROOT.parents) or any(
        out == source or source in out.parents for source in source_dirs
    ):
        raise SystemExit(f"refusing to build into {out}")
    start = time.perf_counter()
    build(out)
    broken = broken_links(out)
    if broken:
        print("\n".join(broken))
        return 1
    files = [path for path in out.rglob("*") if path.is_file()]
    size = sum(f.stat().st_size for f in files)
    count = sum(f.suffix == ".html" for f in files)
    print(f"ok: {count} pages, {size} bytes, {time.perf_counter() - start:.3f} s, links checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
