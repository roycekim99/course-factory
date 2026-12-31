#!/usr/bin/env python3
"""Build the site from site/content and the style tokens in styles/, then check every internal link.

usage: python3 site/build.py [--out DIR]   (default: site/dist)

The pages carry the preset's tokens as CSS variables and no rules that use them: the page design comes later.
"""
import argparse
import html
import re
import shutil
import sys
import time
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "site" / "content"
STYLES = ROOT / "styles"

PAGE = """<!doctype html>
<html lang="en" data-preset="{preset}" data-density="{density}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root {{ {light} }}
@media (prefers-color-scheme: dark) {{ :root {{ {dark} }} }}
</style>
</head>
<body>
{nav}<main>
<h1>{title}</h1>
{body}
</main>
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
    return meta["title"], meta["style"], body.strip()


def install_steps():
    """The commands under "## Install" in the README, so the site cannot drift from it."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("\n## Install\n", 1)[1].split("\n## ", 1)[0]
    blocks = re.findall(r"```bash\n(.*?)```", section, re.S)
    if not blocks:
        raise SystemExit("README.md: no install commands under '## Install'")
    return "\n".join(f"<pre><code>{html.escape(block)}</code></pre>" for block in blocks)


def render(title, style, body, nav):
    tokens = read_tokens(style)

    def variables(mode):
        pairs = [(k.split(".")[1], v) for k, v in tokens.items() if k.startswith(mode + ".")]
        if mode == "light":
            pairs += [(f"font-{k.split('.')[1]}", f'"{v}"') for k, v in tokens.items() if k.startswith("type.")]
        return " ".join(f"--{k}: {v};" for k, v in pairs)

    return PAGE.format(preset=style, density=tokens["density"], title=html.escape(title),
                       light=variables("light"), dark=variables("dark"), nav=nav, body=body)


def build(out):
    presets = sorted(p.stem for p in (STYLES / "presets").glob("*.yaml"))
    written = sorted(p.stem for p in (CONTENT / "presets").glob("*.html"))
    if presets != written:
        raise SystemExit(f"each preset needs one content file: presets {presets}, content {written}")

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    examples = []
    for name in presets:
        title, style, body = read_content(CONTENT / "presets" / f"{name}.html")
        if style != name:
            raise SystemExit(f"{name}.html: style is '{style}', expected '{name}'")
        nav = '<nav><a href="index.html">Course factory</a></nav>\n'
        (out / f"{name}.html").write_text(render(title, style, body, nav), encoding="utf-8")
        examples.append(f'<li><a href="{name}.html">{html.escape(title)}</a></li>')

    title, style, body = read_content(CONTENT / "home.html")
    body = body.replace("<!-- install -->", install_steps())
    body = body.replace("<!-- examples -->", "<ul>\n" + "\n".join(examples) + "\n</ul>")
    (out / "index.html").write_text(render(title, style, body, ""), encoding="utf-8")


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.ids = [], set()
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value:
                self.links.append(value)
            elif key == "id":
                self.ids.add(value)


def broken_links(out):
    """Internal links only. Outside addresses are not fetched, so the result never depends on the network."""
    pages = {p.name: Page(p.read_text(encoding="utf-8")) for p in out.glob("*.html")}
    broken = []
    for name, page in pages.items():
        for link in page.links:
            if re.match(r"[a-z]+:", link):
                continue
            target, _, anchor = link.partition("#")
            target = target or name
            if not (out / target).is_file() or (anchor and anchor not in getattr(pages.get(target), "ids", ())):
                broken.append(f"{name}: broken link {link}")
    return broken


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "site" / "dist")
    out = parser.parse_args().out.resolve()
    # The build empties its output folder, so it must never be a folder that holds the sources.
    if out == ROOT or out in ROOT.parents or out in (ROOT / "site", CONTENT, STYLES):
        raise SystemExit(f"refusing to build into {out}")
    start = time.perf_counter()
    build(out)
    broken = broken_links(out)
    if broken:
        print("\n".join(broken))
        return 1
    files = list(out.iterdir())
    size = sum(f.stat().st_size for f in files)
    print(f"ok: {len(files)} pages, {size} bytes, {time.perf_counter() - start:.3f} s, links checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
