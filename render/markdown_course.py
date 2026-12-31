"""Turn a Markdown course (README.md plus 01-name.md files, the shape in
templates/) into the course source build.py reads. Plain code, standard library.

It reads the Markdown the course skills write: headings, paragraphs, lists,
tables, fenced code (Mermaid included), quotes, pictures, links, bold, italic,
inline code and <details> answers. A block that starts with another HTML tag is
kept as it is.
"""
from __future__ import annotations

import html
import json
import pathlib
import re
import sys
from urllib.parse import quote, unquote

FENCE = re.compile(r"^\s*(```+|~~~+)\s*([\w+-]*)")
ITEM = re.compile(r"^( *)([-*+]|\d+[.)])\s+(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*$")
CHAPTER_SOURCES = re.compile(r"###\s+Chapter\s+(\d+)\b")
PART_SOURCES = re.compile(r"####\s+Part\s+(\d+)\b")
OUTSIDE_LINK = re.compile(r'<a href="(https?://[^"]+)">(.*?)</a>', re.S)
DETAILS = re.compile(r"^\s*<details[^>]*>\s*(?:<summary>(.*?)</summary>)?\s*(.*)$")
ROW = re.compile(r"^\s*\|.*\|\s*$")
RULER = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
LINKED = re.compile(r"""(\s(?:src|href|poster)\s*=\s*)(["'])(.*?)\2""")


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "part"


def plain(s: str) -> str:
    """Markdown inline text as bare words, for titles and descriptions."""
    s = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"[`*]", "", s).strip()


class Markdown:
    def __init__(self, folder: pathlib.Path, links: dict[str, str]):
        self.folder = folder.resolve()
        self.links = {(self.folder / k).resolve(): v for k, v in links.items()}
        self.files: dict[str, pathlib.Path] = {}        # pictures to copy next to the pages

    def url(self, target: str) -> str:
        path, hash_, frag = target.partition("#")
        if re.match(r"(?i)\s*(javascript|data|vbscript):", target):
            return "#"
        if path and "://" not in path and not path.startswith(("/", "mailto:")):
            file = (self.folder / unquote(path)).resolve()
            if file.is_file() and self.folder in file.parents:
                for page_file, page_url in self.links.items():
                    if file.samefile(page_file):
                        return page_url + hash_ + frag
                rel = "files/" + file.relative_to(self.folder).as_posix()
                self.files[rel] = file
                return quote(rel) + hash_ + frag
        return target

    def inline(self, text: str) -> str:
        held: list[str] = []

        def hold(s: str) -> str:
            held.append(s)
            return f"\x00{len(held) - 1}\x00"

        text = re.sub(r"(`+)(.+?)\1", lambda m: hold(f"<code>{html.escape(m.group(2).strip(), quote=False)}</code>"), text)
        text = re.sub(r"\\([\\`*_\[\](){}#+\-.!|<>])", lambda m: hold(html.escape(m.group(1))), text)
        text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)[^)]*\)",
                      lambda m: hold(f'<img src="{html.escape(self.url(m.group(2)))}" alt="{html.escape(m.group(1))}">'), text)
        text = re.sub(r"\[([^\]]*)\]\(((?:[^()\s]|\([^()\s]*\))+)[^)]*\)",
                      lambda m: hold(f'<a href="{html.escape(self.url(m.group(2)))}">') + m.group(1) + hold("</a>"), text)
        text = re.sub(r"<(https?://[^>\s]+)>", lambda m: hold(f'<a href="{html.escape(m.group(1))}">{html.escape(m.group(1))}</a>'), text)
        text = html.escape(text, quote=False)
        text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
        text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", text)
        text = re.sub(r"(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)", r"<i>\1</i>", text)
        while "\x00" in text:
            text = re.sub(r"\x00(\d+)\x00", lambda m: held[int(m.group(1))], text)
        return text

    def raw(self, block: str) -> str:
        """Raw HTML as written, with its local files and chapter links pointed into the site."""
        def point(m: re.Match) -> str:
            target = html.unescape(m.group(3))
            url = self.url(target)
            return m.group(0) if url == target else f'{m.group(1)}"{html.escape(url)}"'

        return LINKED.sub(point, block)

    def blocks(self, lines: list[str]) -> str:
        out: list[str] = []
        i, n = 0, len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
            elif m := FENCE.match(line):
                mark, lang, pad = m.group(1), m.group(2), len(line) - len(line.lstrip())
                body = []
                i += 1
                while i < n and not lines[i].strip().startswith(mark):
                    body.append(lines[i][pad:] if not lines[i][:pad].strip() else lines[i])
                    i += 1
                i += 1
                code = html.escape("\n".join(body), quote=False)
                out.append(f'<figure class="diagram"><pre class="mermaid">{code}</pre></figure>'
                           if lang == "mermaid" else f"<pre><code>{code}</code></pre>")
            elif m := DETAILS.match(line):
                summary, rest = m.group(1), [m.group(2)] if m.group(2) else []
                depth, i = 1, i + 1
                if rest and "</details>" in rest[0]:
                    rest, depth = [rest[0].split("</details>")[0]], 0
                while i < n and depth:
                    line, s = lines[i], lines[i].strip()
                    i += 1
                    if summary is None and depth == 1 and s.startswith("<summary>"):
                        summary, _, s = s.removeprefix("<summary>").partition("</summary>")
                        line = s = s.strip()
                        if not s:
                            continue
                    depth += s.startswith("<details") - s.endswith("</details>")
                    rest.append(line if depth else s.removesuffix("</details>"))
                out.append(f'<details class="solution"><summary>{self.inline(summary or "Answer")}</summary>'
                           f"<div>{self.blocks(rest)}</div></details>")
            elif m := HEADING.match(line):
                level = max(3, len(m.group(1)))
                out.append(f"<h{level}>{self.inline(m.group(2))}</h{level}>")
                i += 1
            elif table_starts(lines, i):
                rows = []
                while i < n and ROW.match(lines[i]):
                    rows.append(cells(lines[i]))
                    i += 1
                head = "".join(f"<th>{self.inline(c)}</th>" for c in rows[0])
                body = "".join("<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
                out.append(f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>")
            elif ITEM.match(line):
                i = self.list_block(lines, i, out)
            elif line.lstrip().startswith(">"):
                quote = []
                while i < n and lines[i].lstrip().startswith(">"):
                    quote.append(re.sub(r"^\s*> ?", "", lines[i]))
                    i += 1
                out.append(f"<blockquote>{self.blocks(quote)}</blockquote>")
            elif re.match(r"^\s*(-{3,}|\*{3,})\s*$", line):
                out.append("<hr>")
                i += 1
            elif re.match(r"^\s*</?(svg|img|figure|div|table|sub|sup|video|iframe|p|br)\b", line):
                raw = []
                while i < n and lines[i].strip():
                    raw.append(lines[i])
                    i += 1
                out.append(self.raw("\n".join(raw)))
            else:
                para = []
                while i < n and lines[i].strip() and not (para and (
                        FENCE.match(lines[i]) or HEADING.match(lines[i]) or ITEM.match(lines[i])
                        or table_starts(lines, i)
                        or lines[i].lstrip().startswith(("<details", ">")))):
                    para.append(lines[i].strip())
                    i += 1
                out.append(f"<p>{self.inline(' '.join(para))}</p>")
        return "\n".join(out)

    def list_block(self, lines: list[str], i: int, out: list[str]) -> int:
        first = ITEM.match(lines[i])
        indent, ordered = len(first.group(1)), first.group(2)[0].isdigit()
        items: list[list[str]] = []
        n = len(lines)
        while i < n:
            m = ITEM.match(lines[i])
            if m and len(m.group(1)) == indent and m.group(2)[0].isdigit() == ordered:
                items.append([m.group(3)])
                width = m.start(3)
            elif lines[i].startswith(" " * (indent + 2)):       # belongs to the item above
                items[-1].append(lines[i][min(width, len(lines[i]) - len(lines[i].lstrip(" "))):])
            elif not lines[i].strip() and i + 1 < n and (lines[i + 1].startswith(" " * (indent + 2)) or (
                    (nxt := ITEM.match(lines[i + 1])) and len(nxt.group(1)) == indent
                    and nxt.group(2)[0].isdigit() == ordered)):
                items[-1].append("")
            else:
                break
            i += 1
        lis = []
        for item in items:
            inner = self.blocks(item)
            if inner.startswith("<p>") and inner.count("<p>") == 1:
                inner = inner.replace("<p>", "", 1).replace("</p>", "", 1)
            lis.append(f"<li>{inner}</li>")
        tag = "ol" if ordered else "ul"
        start = int(first.group(2)[:-1]) if ordered else 1
        out.append(f'<{tag}{f" start={chr(34)}{start}{chr(34)}" if start != 1 else ""}>{"".join(lis)}</{tag}>')
        return i


def table_starts(lines: list[str], i: int) -> bool:
    return bool(ROW.match(lines[i]) and i + 1 < len(lines) and RULER.match(lines[i + 1]))


def lead(body: str) -> tuple[str, str]:
    """(the opening paragraph's text, the rest) of rendered blocks."""
    m = re.match(r"<p>(.*?)</p>\n?", body, re.S)
    return (m.group(1), body[m.end():]) if m else ("", body)


def cells(row: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def split(lines: list[str]) -> tuple[str, list[str], list[tuple[str, list[str]]]]:
    """(the "# " title, the lines before the first "## ", [(heading, lines)])."""
    title, intro, sections, fence = "", [], [], ""
    for line in lines:
        m = FENCE.match(line)
        if fence:
            if line.strip().startswith(fence):
                fence = ""
        elif m:
            fence = m.group(1)
        elif line.startswith("# ") and not title and not sections:
            title = line[2:].strip()
            continue
        elif line.startswith("## "):
            sections.append((line[3:].strip(), []))
            continue
        (sections[-1][1] if sections else intro).append(line)
    return title, intro, sections


def table(lines: list[str]) -> list[list[str]]:
    """The data rows of the first table: those that start with a number."""
    return [c for c in (cells(x) for x in lines if ROW.match(x)) if c[0].isdigit()]


def read_chapters(folder: pathlib.Path, rows: list[list[str]]) -> list[dict]:
    chapters = []
    for k, row in enumerate(rows, 1):
        link = re.search(r"\[(.*?)\]\((.*?\.md)\)", row[1]) if len(row) > 1 else None
        if int(row[0]) != k or not link:
            sys.exit(f"README.md: table of contents row {k} needs the number {k} and a link to its .md file")
        name = unquote(link.group(2))
        file = folder / name
        if not file.is_file():
            sys.exit(f"README.md: links to {name}, which is not there")
        build, hours, needs, why = (row[2:] + [""] * 4)[:4]
        chapters.append({"num": k, "title": plain(link.group(1)), "file": name, "build": plain(build),
                         "hours": plain(hours) or "?", "needs": [int(x) for x in re.findall(r"\d+", needs)],
                         "why": plain(why), "steps": [], "questions": []})
    if not chapters:
        sys.exit("README.md: no chapters in '## Table of contents'")
    for c in chapters:
        if any(not 1 <= x <= len(chapters) or x == c["num"] for x in c["needs"]):
            sys.exit(f"README.md: chapter {c['num']} needs a chapter that is not there")
    return chapters


def page(meta: dict, sections: list[tuple[str, str, str]]) -> str:
    head = json.dumps(meta).replace("-->", "--\\u003e").replace("{{", "{\\u007b")
    body = "".join(f'<section id="{sid}" data-title="{html.escape(t)}">\n<h2>{html.escape(t)}</h2>\n{b}\n</section>\n'
                   for sid, t, b in sections)
    return f"<!-- meta {head} -->\n{safe(body)}"


def safe(body: str) -> str:
    """Keep build.py from reading course text as one of its own markers."""
    return body.replace("{{", "&#123;&#123;").replace("<!-- viz:", "<!-- viz ")


def page_sources(lines: list[str]) -> tuple[list[str], dict[int, dict[int | None, list[str]]], list[str]]:
    """Split the README's Sources section: (the lines before the first `###`
    heading, {chapter number: {part number: its lines}}, the headings that name
    no chapter or part). Part None is the chapter's opening page: the lines under
    `### Chapter N` before any `#### Part M` heading. A page with no lines of its
    own is left out."""
    note: list[str] = []
    own: dict[int, dict[int | None, list[str]]] = {}
    stray: list[str] = []
    here, chapter = note, 0
    for line in lines:
        if line.startswith("### "):
            m = CHAPTER_SOURCES.match(line)
            chapter = int(m.group(1)) if m else 0
            here = own.setdefault(chapter, {}).setdefault(None, []) if m else []
            if not m:
                stray.append(line.strip())
        elif line.startswith("#### "):
            m = PART_SOURCES.match(line)
            here = own[chapter].setdefault(int(m.group(1)), []) if m and chapter else []
            if not (m and chapter):
                stray.append(line.strip())
        else:
            here.append(line)
    kept = {c: {p: x for p, x in parts.items() if any(y.strip() for y in x)} for c, parts in own.items()}
    return note, {c: parts for c, parts in kept.items() if parts}, stray


def chapter_pages(md: Markdown, ch: dict, note: list[str],
                  own: dict[int | None, list[str]]) -> tuple[dict[str, str], list[dict], set[int]]:
    """The pages of one chapter, the roadmap nodes of its sub chapters and the
    numbers of its parts. The pages are the opening page, one page per part, then
    the finish page with the quiz. own is this chapter's source lines by part
    number, as page_sources gives them."""
    num = ch["num"]
    text = (md.folder / ch["file"]).read_text(encoding="utf-8-sig")
    _, intro, sections = split(text.splitlines())
    opening, parts, finish = [], [], []
    for heading, lines in sections:
        m = re.match(r"Part (\d+):\s*(.+)", heading)
        if m:
            parts.append((int(m.group(1)), plain(m.group(2)), lines))
        else:
            (finish if parts else opening).append((heading, lines))

    def sources(mine: list[str], texts: list[str]) -> str:
        """What one page shows under Sources: the lines the README lists for it,
        then every outside link in the page's own text that is not listed yet."""
        listed = md.blocks(note + mine)
        found = [m for text in texts for m in OUTSIDE_LINK.finditer(text)]
        if not mine and not found:
            return ""
        cited: dict[str, str] = {}
        for m in found:
            if f'href="{m.group(1)}"' not in listed:
                cited.setdefault(m.group(1), m.group(2))
        if not cited:
            return listed
        return listed + "<ul>" + "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in cited.items()) + "</ul>"

    def make(mine: list[str], title: str, lede: str, objectives: list[str],
             body: list[tuple[str, str, str]], short: str | None = None) -> str:
        return page({"title": title, "short": short or title, "description": f"{ch['title']}: {title}",
                     "lede": lede, "objectives": objectives,
                     "sources": sources(mine, [lede, *objectives, *(b for _, _, b in body)])}, body)

    def section(heading: str, lines: list[str]) -> tuple[str, str, str]:
        sid = "quiz" if heading == "Chapter quiz" else slug(heading)
        return sid, plain(heading), md.blocks(lines)

    can_do = " ".join(x.strip() for x in intro if x.strip())
    lede = md.inline(f"You build: {ch['build']}") if ch["build"] else ""
    pages = {f"ch{num:02d}": make(own.get(None, []), ch["title"], lede, [md.inline(can_do)] if can_do else [],
                                  [section(h, b) for h, b in opening])}
    nodes: list[dict] = []

    def add(title: str, body: str) -> None:
        pid = f"c{num:02d}-p{len(nodes) + 1}"
        pages[pid] = body
        nodes.append({"id": pid, "name": title, "short": title, "needs": [nodes[-1]["id"]] if nodes else []})

    for number, title, lines in parts:
        cut = next((i for i, x in enumerate(lines) if x.startswith("**Check:**")), len(lines))
        idea, check = lines[:cut], lines[cut:]
        lede, how = lead(md.blocks(idea))
        body = [("idea", "How it works", how)] if how else []
        question = ""
        if check:
            stop = next((i for i, x in enumerate(check) if x.lstrip().startswith("<details") or not x.strip()), len(check))
            question = md.inline(" ".join(x.strip() for x in check[:stop]).removeprefix("**Check:**").strip())
            body.append(("check", "Check", md.blocks([check[0].removeprefix("**Check:**").strip(), *check[1:]])))
        add(title, make(own.get(number, []), title, lede, [f"Answer this: {question}"] if question else [], body))
    if finish:
        title = "Put it together and take the quiz"
        add(title, make([], title, "The whole chapter once more, then the project and the quiz without looking.",
                        ["finish the chapter project on your own", "answer the chapter quiz"],
                        [section(h, b) for h, b in finish], "Finish and quiz"))
    ch["steps"] = [n["id"] for n in nodes]
    return pages, nodes, {number for number, _, _ in parts}


def convert(folder: pathlib.Path, out: pathlib.Path) -> dict:
    """Write the course source for the Markdown course in folder into out. Returns
    the style preset the learner brief names and the pictures to copy."""
    readme = folder / "README.md"
    if not readme.is_file():
        sys.exit(f"{folder}: neither data/course.json nor README.md is there")
    title, intro, sections = split(readme.read_text(encoding="utf-8-sig").splitlines())
    named = dict(sections)
    chapters = read_chapters(folder, table(named.get("Table of contents", [])))
    md = Markdown(folder, {c["file"]: f"chapter-{c['num']}.html" for c in chapters}
                  | {"README.md": "index.html"})
    questions = {}
    for row in table(named.get("Questions and their home chapter", [])):
        home = re.sub(r"\D", "", row[-1])
        if len(row) >= 3 and home and 1 <= int(home) <= len(chapters):
            questions[row[0]] = plain(row[1])
            chapters[int(home) - 1]["questions"].append(int(row[0]))
    sources = md.blocks(named.get("Sources", []))          # the overview shows every line
    note, own, stray = page_sources(named.get("Sources", []))
    bare = [str(c["num"]) for c in chapters if c["num"] not in own]
    if sources and bare:
        print(f"README.md: no sources for chapter {', '.join(bare)}; put their links under a '### Chapter N' heading",
              file=sys.stderr)

    (out / "content").mkdir(parents=True)
    (out / "data").mkdir()
    nodes: list[dict] = []
    for ch in chapters:
        mine = own.get(ch["num"], {})
        pages, made, numbers = chapter_pages(md, ch, note, mine)
        stray += [f"#### Part {p} (chapter {ch['num']})" for p in mine if p is not None and p not in numbers]
        if made:          # a chapter starts where the chapters it needs end
            made[0]["needs"] = [chapters[x - 1]["steps"][-1] for x in ch["needs"]
                                if x < ch["num"] and chapters[x - 1]["steps"]]
        nodes += made
        for pid, body in pages.items():
            (out / "content" / f"{pid}.html").write_text(body, encoding="utf-8")

    stray += [f"### Chapter {n}" for n in own if not 1 <= n <= len(chapters)]
    if stray:
        print(f"README.md: no page for source heading {', '.join(map(repr, stray))}; "
              "their links show on the overview only", file=sys.stderr)

    title = plain(title) or folder.name
    lede, rest = lead(md.blocks(intro))
    others = [(slug(h), plain(h), md.blocks(b)) for h, b in sections
              if h not in ("Learner brief", "Table of contents", "Questions and their home chapter", "Sources")]
    about = {"title": title, "description": title, "lede": lede}
    index = page(about, others) + safe(rest) + "\n<!-- start -->\n<!-- parts -->\n"
    if sources:
        index += f'<section id="sources" data-title="Sources" class="sources"><h2>Sources</h2>{safe(sources)}</section>'
    (out / "content" / "index.html").write_text(index, encoding="utf-8")
    contents = page({"title": "Table of contents", "description": f"{title}: table of contents",
                     "lede": "Every chapter, what you build in it and what it needs first."}, []) + "<!-- chapters -->\n"
    (out / "content" / "contents.html").write_text(contents, encoding="utf-8")
    for c in chapters:
        del c["file"]
    (out / "data" / "course.json").write_text(json.dumps({
        "title": title, "parts": [{"title": "Chapters", "chapters": chapters}], "questions": questions,
        "sources_note": "The sources for this page. Go to them when you want more than this page gives you."}),
        encoding="utf-8")
    (out / "data" / "roadmap.json").write_text(json.dumps({"nodes": nodes}), encoding="utf-8")
    style = re.search(r"(?m)^\s*[-*]\s*Style preset:[ \t]*(\S+)", "\n".join(named.get("Learner brief", [])))
    name = style.group(1).rstrip(".").strip("`").rstrip(".") if style else None
    return {"style": name if name and name != "auto" else None, "files": md.files}
