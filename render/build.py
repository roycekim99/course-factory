#!/usr/bin/env python3
"""Turn a course folder into a website: one HTML page per chapter and sub chapter.

    python3 build.py <course folder> <out folder> [--style NAME] [--title TEXT]

The course folder is either a Markdown course (README.md plus 01-name.md files, the
shape in templates/) or a course source (data/course.json, data/roadmap.json,
content/*.html, and optionally data/terms/, visuals/ and examples/). A Markdown
course is turned into a course source first.

In a course source, content/index.html and content/contents.html are the overview
and the table of contents, chNN.html opens chapter NN, chNN-K-name.html is a sub
chapter of it, and any other file is named after its step id in roadmap.json.
Each starts with <!-- meta {json} --> (title, description, lede; chapter pages
also need objectives, and may set short and sources) and holds
<section id="..." data-title="..."> blocks. The markers they can use are listed
with the patterns below. Plain code, standard library only,
no network and no AI calls. The pages use relative paths, so they open from any
folder.
"""
from __future__ import annotations

import argparse
import html
import json
import pathlib
import re
import shutil
import sys
import tempfile

import markdown_course

HERE = pathlib.Path(__file__).resolve().parent
STYLES = HERE.parent / "styles"
MARKER = ".course-site"          # marks a folder this script wrote, so it may replace it


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def read_json(path: pathlib.Path):
    return json.loads(path.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- content files

META_RE = re.compile(r"\A\s*<!--\s*meta\s*(\{.*?\})\s*-->", re.S)
SECTION_RE = re.compile(r'<section id="([a-z0-9-]+)" data-title="([^"]+)"')
VIZ_RE = re.compile(r"<!--\s*viz:\s*([a-z0-9-]+)\s*-->")
OPENING_RE = re.compile(r"ch(\d\d)")                      # content/ch01.html
OWN_RE = re.compile(r"ch(\d\d)-(\d+)-[a-z0-9-]+")          # content/ch01-2-streaming.html
NUM_RE = re.compile(r"\{\{n:([a-z0-9-]+)\}\}")            # {{n:git}} is that page's number
ASKED_RE = re.compile(r"\{\{q:(\d+)\}\}")                 # {{q:3}} is interview question 3
TERM_RE = re.compile(r"\{\{t:([a-z0-9-]+)(?:\|([^}]+))?\}\}")  # {{t:token|tokens}}
# {{code:examples/ch01/a.py}} is that file as a code block; add #name for the lines
# between "# region: name" and "# endregion" (// in TypeScript)
CODE_RE = re.compile(r"\{\{code:(examples/ch\d\d[a-z]*/[\w./-]+?)(?:#([\w-]+))?\}\}")


def load_content(path: pathlib.Path) -> tuple[dict, str]:
    raw = path.read_text(encoding="utf-8")
    m = META_RE.match(raw)
    if not m:
        sys.exit(f"{path}: missing <!-- meta {{...}} --> header")
    return json.loads(m.group(1)), raw[m.end():]


# ---------------------------------------------------------------- course model

class Course:
    """Chapters, pages, numbering and links. A page id is a roadmap step id,
    chNN (the opening page of a chapter) or chNN-K-name (its own sub chapter).
    Each content file is read once, here."""

    def __init__(self, root: pathlib.Path, title: str | None = None):
        data = read_json(root / "data" / "course.json")
        self.nodes = {n["id"]: n for n in read_json(root / "data" / "roadmap.json")["nodes"]}
        self.step_order = list(self.nodes)
        self.parts = data["parts"]
        self.title = title or data.get("title") or root.name
        self.back: tuple[str, str] | None = None  # (address, text) of a link out of this course
        self.question_label = data.get("question_label", "Question")
        self.sources_note = data.get("sources_note", "Everything on this page was checked against these "
                                     "official pages. Go to them when you want more than this page gives you.")
        self.questions = {int(k): v for k, v in data.get("questions", {}).items()}
        self.chapters = [c for p in self.parts for c in p["chapters"]]
        self.root, self.visuals = root, root / "visuals"
        self.terms: dict[int, dict] = {}
        for f in sorted((root / "data" / "terms").glob("ch*.json")):
            self.terms[int(f.stem[2:])] = read_json(f)

        self.meta: dict[str, dict] = {}
        self.body: dict[str, str] = {}
        self.page_file: dict[str, pathlib.Path] = {}
        self.chapter_of: dict[str, int] = {}
        own: dict[int, list[tuple[int, str]]] = {}
        for f in sorted((root / "content").glob("*.html")):
            pid = f.stem
            if pid in ("index", "contents"):
                continue
            sub, opening = OWN_RE.fullmatch(pid), OPENING_RE.fullmatch(pid)
            if sub or opening:
                num = int((sub or opening).group(1))
                if not 1 <= num <= len(self.chapters):
                    sys.exit(f"{f}: there is no chapter {num}")
                self.chapter_of[pid] = num
                if sub:
                    own.setdefault(num, []).append((int(sub.group(2)), pid))
            elif pid not in self.nodes:
                sys.exit(f"{f}: no chapter owns this file")
            self.page_file[pid] = f
            self.meta[pid], self.body[pid] = load_content(f)

        self.number: dict[str, str] = {}
        self.subs: dict[int, list[str]] = {}          # sub chapter ids, written or not
        self.opening: dict[int, str] = {}
        for c in self.chapters:
            num = c["num"]
            self.subs[num] = c["steps"] + [pid for _, pid in sorted(own.get(num, []))]
            for i, pid in enumerate(self.subs[num], 1):
                self.number[pid] = f"{num}.{i}"
                self.chapter_of[pid] = num
            if f"ch{num:02d}" in self.body:
                self.opening[num] = f"ch{num:02d}"
        self.after: dict[str, list[str]] = {nid: [] for nid in self.nodes}
        for nid in self.nodes:
            for need in self.nodes[nid]["needs"]:
                self.after[need].append(nid)
        self.answered: dict[int, str] = {}            # question number -> page that answers it
        for pid, body in self.body.items():
            for q in ASKED_RE.findall(body):
                self.answered[int(q)] = pid

    def pages(self, num: int) -> list[str]:
        """The written pages of a chapter, in reading order."""
        head = [self.opening[num]] if num in self.opening else []
        return head + [p for p in self.subs[num] if p in self.body]

    def reading_order(self) -> list[str]:
        return [p for c in self.chapters for p in self.pages(c["num"])]

    def name(self, pid: str) -> str:
        if pid in self.nodes:
            return self.nodes[pid]["name"]
        if OPENING_RE.fullmatch(pid):
            return self.chapters[self.chapter_of[pid] - 1]["title"]
        return self.meta[pid]["title"]

    def short(self, pid: str) -> str:
        if pid in self.nodes:
            return self.nodes[pid]["short"]
        return self.meta[pid].get("short", self.name(pid))

    def label(self, pid: str) -> str:
        num = self.number.get(pid)
        return f"{num} {self.short(pid)}" if num else f"Chapter {self.chapter_of[pid]}"

    def slug(self, pid: str) -> str:
        num = self.number.get(pid)
        if not num:
            return f"chapter-{self.chapter_of[pid]}.html"
        return f'{num.replace(".", "-")}-{slugify(self.short(pid))}.html'

    def href(self, pid: str) -> str:
        """A written page links to itself; any other step links to its line in
        the table of contents, where it is marked as coming."""
        return self.slug(pid) if pid in self.body else f"contents.html#step-{pid}"

    def chapter_href(self, num: int) -> str:
        return self.slug(self.opening[num]) if num in self.opening else f"contents.html#chapter-{num}"

    def direct_next(self, nid: str) -> str | None:
        """The one page that follows this one: the first dependent inside the
        same chapter, else the first dependent in course order. Every other
        dependent is a side branch."""
        deps = sorted(self.after[nid], key=self.course_order)
        if not deps:
            return None
        same = [d for d in deps if self.chapter_of[d] == self.chapter_of[nid]]
        return (same or deps)[0]

    def course_order(self, nid: str) -> tuple[int, int]:
        num = self.chapter_of[nid]
        return num, self.subs[num].index(nid)

    def note(self, chapter: int, term: str, where: str) -> str:
        """A chapter's own note first, then any other chapter's."""
        for n in [chapter, *sorted(self.terms)]:
            if term in self.terms.get(n, {}):
                return self.terms[n][term]
        sys.exit(f"{where}: no hover note for term {term!r} in data/terms/")

    def render(self, pid: str, body: str, chapter: int) -> str:
        """Fill the markers in a content file: drawings, numbers, questions, terms, code."""
        def viz(m: re.Match) -> str:
            f = self.visuals / f"{m.group(1)}.html"
            if not f.is_file():
                sys.exit(f"{pid}: visual {m.group(1)} not found in visuals/")
            return f.read_text(encoding="utf-8").strip()

        def asked(m: re.Match) -> str:
            q = int(m.group(1))
            return (f'<h3 class="iq" id="q{q}" data-q="{q}">{esc(self.question_label)} {q}: '
                    f'{esc(self.questions[q])}</h3>')

        tips = 0

        def term(m: re.Match) -> str:
            nonlocal tips
            tips += 1
            tid = f"tip-{m.group(1)}-{tips}"
            return (f'<span class="term" tabindex="0" aria-describedby="{tid}">'
                    f'{m.group(2) or m.group(1).replace("-", " ")}<span class="tip" role="tooltip" '
                    f'id="{tid}">{esc(self.note(chapter, m.group(1), pid))}</span></span>')

        def code(m: re.Match) -> str:
            f = self.root / m.group(1)
            if not f.is_file():
                sys.exit(f"{pid}: {m.group(1)} not found")
            text = f.read_text(encoding="utf-8")
            if m.group(2):
                found = re.search(rf"^[ \t]*(?:#|//) region: {m.group(2)}\n(.*?)^[ \t]*(?:#|//) endregion",
                                  text, re.S | re.M)
                if not found:
                    sys.exit(f"{pid}: {m.group(1)} has no region {m.group(2)}")
                text = found.group(1)
            else:
                text = re.sub(r"^[ \t]*(?:#|//) (region: [\w-]+|endregion)\n", "", text, flags=re.M)
            return f"<pre><code>{html.escape(text.rstrip(), quote=False)}</code></pre>"

        body = VIZ_RE.sub(viz, body)
        body = NUM_RE.sub(lambda m: self.number[m.group(1)], body)
        body = ASKED_RE.sub(asked, body)
        return CODE_RE.sub(code, TERM_RE.sub(term, body))     # code last: nothing edits it


# ---------------------------------------------------------------- page parts

ICON_MENU = ('<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">'
             '<path d="M3 5h14M3 10h14M3 15h14" stroke="currentColor" '
             'stroke-width="1.8" stroke-linecap="round"/></svg>')
ICON_THEME = ('<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true">'
              '<circle cx="10" cy="10" r="7.2" fill="none" stroke="currentColor" '
              'stroke-width="1.8"/><path d="M10 2.8a7.2 7.2 0 0 1 0 14.4z" '
              'fill="currentColor"/></svg>')


MERMAID = """<script src="https://cdn.jsdelivr.net/npm/mermaid@13.0.0/dist/mermaid.min.js" integrity="sha384-TxQHtmX41zT7+Usuq2Lc2q3Scx8O5jnvSSzQp9Gc4i6ikEsihcZ8gi3eLehP3b5F" crossorigin="anonymous"></script>
<script>(function(){if(!window.mermaid)return;var r=document.documentElement,n=[].slice.call(document.querySelectorAll("pre.mermaid"));
n.forEach(function(e){e.dataset.src=e.textContent});
function draw(){var d=r.dataset.theme?r.dataset.theme==="dark":matchMedia("(prefers-color-scheme: dark)").matches;
n.forEach(function(e){e.removeAttribute("data-processed");e.textContent=e.dataset.src});
mermaid.initialize({startOnLoad:false,theme:d?"dark":"neutral",securityLevel:"strict"});mermaid.run({nodes:n})}
draw();new MutationObserver(draw).observe(r,{attributeFilter:["data-theme"]})})()</script>
"""


def toc(course: Course, current: str | None) -> str:
    def home(href: str, text: str) -> str:
        cur = ' is-current" aria-current="page' if current == href else ""
        return f'<a class="toc-home{cur}" href="{href}">{text}</a>'

    out = ['<div class="toc" id="toc">', home(*course.back) if course.back else "",
           home("index.html", "Course overview"), home("contents.html", "Table of contents")]
    cur_ch = course.chapter_of.get(current, 1)
    for i, part in enumerate(course.parts, 1):
        out.append(f'<p class="side-title toc-part">{esc(part["title"])}</p>')
        for c in part["chapters"]:
            num = c["num"]
            state = "" if course.pages(num) else '<span class="tag">coming</span>'
            out.append(f'<details class="toc-ch"{" open" if num == cur_ch else ""}>'
                       f'<summary><span class="ch-num">{num}</span>'
                       f'<span class="ch-title">{esc(c["title"])}</span>{state}</summary><ol>')
            if num in course.opening:
                out.append(toc_item(course, course.opening[num], current))
            out.extend(toc_item(course, pid, current) for pid in course.subs[num])
            if not course.pages(num):
                out.append(f'<li><a href="contents.html#chapter-{num}"><span>Coming. '
                           'See what it covers</span></a></li>')
            out.append("</ol></details>")
    out.append("</div>")
    return "".join(out)


def toc_item(course: Course, pid: str, current: str | None) -> str:
    num = course.number.get(pid, "")
    numspan = f'<span class="num">{num}</span>' if num else ""
    text = esc(course.name(pid)) if num else "Start here"
    if pid in course.body:
        cur = ' class="is-current" aria-current="page"' if pid == current else ""
        return f'<li><a href="{course.slug(pid)}"{cur}>{numspan}<span>{text}</span></a></li>'
    return f'<li class="todo">{numspan}<span>{text}</span></li>'


def graph(course: Course, nid: str) -> str:
    """Local graph: the pages this page needs (before) and the pages that need
    it (after). Drawn as inline SVG with a link on every node."""
    before = sorted(course.nodes[nid]["needs"], key=course.course_order)
    after = sorted(course.after[nid], key=course.course_order)
    direct = course.direct_next(nid)
    W, ROW, PILL_H, X_IN = 256, 38, 28, 30
    rows: list[tuple[str, str]] = ([(b, "before") for b in before] + [(nid, "here")] +
                                   [(a, "direct" if a == direct else "side") for a in after])
    H = ROW * len(rows) + 10
    here_i = len(before)
    cy = lambda i: 5 + ROW * i + ROW // 2           # noqa: E731
    parts = [f'<svg class="graph-svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
             f'role="img" aria-label="Pages connected to {esc(course.label(nid))}">']
    for i, (rid, kind) in enumerate(rows):          # edges first, under the nodes
        if kind == "here":
            continue
        y0, y1 = cy(here_i), cy(i)
        d = f"M12 {y0} L12 {y1 - 8 if y1 > y0 else y1 + 8} Q12 {y1} 20 {y1} L{X_IN} {y1}"
        parts.append(f'<path class="edge edge-{kind}" data-from="{nid if y1 > y0 else rid}" '
                     f'data-to="{rid if y1 > y0 else nid}" d="{d}"/>')
        if y1 > y0:
            parts.append(f'<path class="arrow arrow-{kind}" d="M{X_IN - 7} {y1 - 4} '
                         f'L{X_IN - 1} {y1} L{X_IN - 7} {y1 + 4}"/>')
    if before:
        parts.append(f'<path class="arrow arrow-before" d="M8 {cy(here_i) - 14} L12 '
                     f'{cy(here_i) - 8} L16 {cy(here_i) - 14}"/>')
    for i, (rid, kind) in enumerate(rows):
        x = 4 if kind == "here" else X_IN
        w = W - x - 4
        y = cy(i) - PILL_H // 2
        text = course.label(rid)
        text = text if len(text) <= 28 else text[:27] + "…"
        todo = "" if rid in course.body else " node-todo"
        node = (f'<rect x="{x}" y="{y}" width="{w}" height="{PILL_H}" rx="8"/>'
                f'<text x="{x + 10}" y="{cy(i) + 4.5}">{esc(text)}</text>')
        if kind == "here":
            parts.append(f'<g class="node node-here" data-node="{rid}">{node}</g>')
        else:
            parts.append(f'<a href="{course.href(rid)}" class="node node-{kind}{todo}" '
                         f'data-node="{rid}"><title>{esc(course.nodes[rid]["name"])}'
                         f'{"" if rid in course.body else " (coming)"}</title>'
                         f'{node}</a>')
    parts.append("</svg>")
    legend = ['<ul class="graph-legend">']
    if before:
        legend.append('<li><i class="lg lg-before"></i>comes before this page</li>')
    if direct:
        legend.append('<li><i class="lg lg-direct"></i>next step toward the goal</li>')
    if len(after) > 1:
        legend.append('<li><i class="lg lg-side"></i>also builds on this page</li>')
    legend.append("</ul>")
    if not before and not after:
        legend = ['<p class="graph-empty">No other page is linked to this one.</p>']
    return ('<div class="graph" id="graph"><p class="side-title">Connected pages</p>'
            + "".join(parts) + "".join(legend) + "</div>")


def start_page(course: Course) -> str:
    """The first written page of the course."""
    return course.reading_order()[0]


def no_graph(course: Course) -> str:
    first = start_page(course)
    return ('<div class="graph" id="graph"><p class="side-title">Connected pages</p>'
            '<p class="graph-empty">A sub chapter with links to other pages shows them here. '
            f'<a href="{course.slug(first)}">The first written page is '
            f'{esc(course.label(first))}</a>.</p></div>')


def jump(sections: list[tuple[str, str]]) -> str:
    items = "".join(f'<li><a href="#{sid}">{esc(title)}</a></li>' for sid, title in sections)
    return ('<aside class="jump" aria-label="On this page"><details class="jump-box" open>'
            f'<summary>On this page</summary><ol id="jump-list">{items}</ol></details></aside>')


def shell(site: str, title: str, desc: str, sidebar: str, main: str, aside: str) -> str:
    extra = MERMAID if '<pre class="mermaid">' in main else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<script>try{{var t=localStorage.getItem("course-theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}document.documentElement.classList.add("js")</script>
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to the page</a>
<input type="checkbox" id="nav-toggle" class="nav-toggle" aria-label="Show contents">
<header class="topbar">
<label for="nav-toggle" class="icon-btn menu-btn" title="Contents">{ICON_MENU}<span class="sr">Contents</span></label>
<a class="brand" href="index.html">{esc(site)}</a>
<button type="button" class="icon-btn theme-btn" id="theme-btn" title="Switch between light and dark">{ICON_THEME}<span class="sr">Switch between light and dark</span></button>
</header>
<div class="layout">
<nav class="sidebar" aria-label="Course contents">{sidebar}</nav>
<label for="nav-toggle" class="scrim"><span class="sr">Close contents</span></label>
<main id="main">{main}</main>
{aside}
</div>
<script src="assets/site.js" defer></script>
{extra}</body>
</html>
"""


def sources_block(sources: list[dict] | str, note: str) -> str:
    """A list of sources, or the ready HTML of a Markdown course's Sources section."""
    if not isinstance(sources, str):
        sources = "<ol>" + "".join(
            f'<li><a href="{esc(s["url"])}" rel="noopener">{esc(s["label"])}</a>'
            f'{" " + esc(s["note"]) if s.get("note") else ""}</li>' for s in sources) + "</ol>"
    return ('<section id="sources" data-fixed="sources" class="sources"><h2>Sources</h2>'
            f'<p>{esc(note)}</p>{sources}</section>')


def section_titles(body: str) -> list[tuple[str, str]]:
    return [(sid, html.unescape(title)) for sid, title in SECTION_RE.findall(body)]


def lesson_page(course: Course, pid: str) -> str:
    meta, num = course.meta[pid], course.chapter_of[pid]
    body = course.render(pid, course.body[pid], num)
    sections = section_titles(body)
    ch = course.chapters[num - 1]
    objectives = "".join(f"<li>{o}</li>" for o in meta["objectives"])
    cut = body.find('<section id="exercises"')          # exercises go last, after sources
    if cut < 0:
        cut = body.find('<section id="quiz"')
    body, exercises = (body[:cut], body[cut:]) if cut >= 0 else (body, "")
    order = course.reading_order()
    i = order.index(pid)
    prev_l = (f'<a class="pager-prev" href="{course.slug(order[i - 1])}"><small>Previous</small>'
              f'{esc(course.label(order[i - 1]))}</a>' if i else
              '<a class="pager-prev" href="index.html"><small>Previous</small>Course overview</a>')
    next_l = (f'<a class="pager-next" href="{course.slug(order[i + 1])}"><small>Next</small>'
              f'{esc(course.label(order[i + 1]))}</a>' if i + 1 < len(order) else
              '<a class="pager-next" href="contents.html"><small>Next</small>'
              'Table of contents</a>')
    opening = pid == course.opening.get(num)
    hnum = f"Chapter {num}" if opening else course.number[pid]
    sources = meta.get("sources", [])
    main = f"""<article class="lesson" data-page="{pid}">
<p class="crumb"><a href="contents.html#chapter-{num}">Chapter {num}: {esc(ch["title"])}</a></p>
<h1><span class="h-num">{hnum}</span> {esc(course.name(pid))}</h1>
<p class="lede">{meta["lede"]}</p>
<section class="objectives" id="objectives" data-fixed="objectives"><h2>What you can do after</h2><ul>{objectives}</ul></section>
{body}
{sources_block(sources, course.sources_note) if sources else ""}
{exercises}
<nav class="pager" aria-label="Previous and next page">{prev_l}{next_l}</nav>
</article>"""
    if sources:
        sections.append(("sources", "Sources"))
    sections.sort(key=lambda s: s[0] in ("exercises", "quiz"))        # exercises last
    side = toc(course, pid) + (graph(course, pid) if pid in course.nodes else no_graph(course))
    return shell(course.title, f"{hnum} {course.name(pid)} · {course.title}", meta["description"], side, main,
                 jump(sections))


def overview_parts(course: Course) -> str:
    out = []
    for i, part in enumerate(course.parts, 1):
        items = "".join(
            f'<li><a href="{course.chapter_href(c["num"])}">{esc(c["title"])}</a>'
            f'{"" if course.pages(c["num"]) else " <span class=tag>coming</span>"}</li>'
            for c in part["chapters"])
        first = part["chapters"][0]["num"]
        out.append(f'<h3>{esc(part["title"])}</h3><ol start="{first}">{items}</ol>')
    return "".join(out)


def contents_chapter(course: Course, c: dict) -> str:
    num = c["num"]
    needs = [f'<a href="#chapter-{n}">Chapter {n}</a>' for n in c["needs"]]
    needs = ", ".join(([esc(c["needs_note"])] if c.get("needs_note") else []) + needs)
    state = "" if course.pages(num) else ' <span class="tag">coming</span>'
    title = esc(c["title"])
    if num in course.opening:
        title = f'<a href="{course.chapter_href(num)}">{title}</a>'
    steps = []
    for pid in course.subs[num]:
        nm = f'<span class="num">{course.number[pid]}</span>'
        if pid in course.body:
            steps.append(f'<li id="step-{pid}">{nm}<a href="{course.slug(pid)}">{esc(course.name(pid))}</a></li>')
        else:
            steps.append(f'<li id="step-{pid}" class="todo">{nm}<span>{esc(course.name(pid))}</span>'
                         '<span class="tag">coming</span></li>')
    asked = []
    for q in c["questions"]:
        pid = course.answered.get(q)
        link = (f' <a href="{course.slug(pid)}#q{q}">Read the answer</a>' if pid else "")
        asked.append(f'<li data-q="{q}" value="{q}">{esc(course.questions[q])}{link}</li>')
    return (f'<div class="ch-card" id="chapter-{num}"><h3><span class="h-num">Chapter {num}</span> '
            f'{title}{state}</h3><p><b>You build:</b> {esc(c["build"])}</p>'
            f'<p class="ch-facts">About {esc(c["hours"])} hours of study. Needs: {needs or "nothing"}.</p>'
            f'<p><b>Why it sits here:</b> {esc(c["why"])}</p>'
            + (f'<ol class="ch-steps">{"".join(steps)}</ol>' if steps else "")
            + (f'<p><b>{esc(course.question_label)}s</b></p><ol class="iq-list">{"".join(asked)}</ol>' if asked else "")
            + "</div>")


def front_page(course: Course, name: str, root: pathlib.Path) -> str:
    """The overview (index) and the table of contents (contents)."""
    meta, body = load_content(root / "content" / f"{name}.html")
    body = course.render(name, body, 0)
    sections = section_titles(body)
    first = start_page(course)
    body = body.replace("<!-- parts -->", overview_parts(course))
    body = body.replace("<!-- start -->", f'<p><a class="start-btn" href="{course.slug(first)}">'
                        f'Start with {esc(course.label(first))}</a></p>')
    if "<!-- chapters -->" in body:
        blocks = []
        for i, part in enumerate(course.parts, 1):
            note = f'<p>{esc(part["note"])}</p>' if part.get("note") else ""
            cards = "".join(contents_chapter(course, c) for c in part["chapters"])
            blocks.append(f'<section id="part-{i}" data-title="{esc(part["title"])}">'
                          f'<h2>{esc(part["title"])}</h2>{note}{cards}</section>')
            sections.append((f"part-{i}", part["title"]))
        body = body.replace("<!-- chapters -->", "".join(blocks))
    main = f"""<article class="lesson overview" data-page="{name}">
<h1>{esc(meta["title"])}</h1>
<p class="lede">{meta["lede"]}</p>
{body}
</article>"""
    return shell(course.title, f'{meta["title"]} · {course.title}', meta["description"],
                 toc(course, f"{name}.html") + no_graph(course), main, jump(sections))


# ---------------------------------------------------------------- style presets

def read_tokens(path: pathlib.Path) -> dict:
    """The preset files are two levels of `key: "value"`, so no YAML library is needed."""
    tokens, group = {}, ""
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r'( *)([\w-]+):\s*"?([^"]*?)"?\s*(?:\s# .*)?$', line)
        if not m:
            continue
        indent, key, value = m.groups()
        if indent:
            tokens[f"{group}.{key}"] = value
        else:
            group = key
    return tokens


def preset_css(style: str | None) -> str:
    """CSS variables for a style preset (a name in styles/presets/ or a path). The
    default preset, or none, leaves the stylesheet as it is."""
    if not style or style == "default":
        return ""
    path = pathlib.Path(style).expanduser()
    if not path.is_file():
        path = STYLES / "presets" / f"{style}.yaml"
    if not path.is_file():
        sys.exit(f"no style preset {style!r}: give a name from styles/presets/ or a file")
    t = read_tokens(path)
    bad = [v for v in t.values() if re.search(r"[<>{};]", v)]
    if bad:
        sys.exit(f"{path}: not a plain value: {bad[0]!r}")

    def colours(mode: str) -> str:
        bg, surface, text, muted, accent = (t[f"{mode}.{k}"] for k in
                                            ("background", "surface", "text", "muted", "accent"))
        mix = lambda a, pct, b: f"color-mix(in srgb,{a} {pct}%,{b})"      # noqa: E731
        return (f"--bg:{bg};--surface:{surface};--surface-2:{mix(text, 6, surface)};"
                f"--line:{mix(text, 16, bg)};--line-2:{mix(text, 28, bg)};"
                f"--ink:{text};--ink-2:{muted};--ink-3:{muted};"
                f"--accent:{accent};--accent-soft:{mix(accent, 14, surface)};--on-solid:{bg};"
                f"--code-bg:{mix(text, 8, bg)}")

    fonts = (f'--sans:"{t["type.body"]}",ui-sans-serif,system-ui,sans-serif;'
             f'--mono:"{t["type.code"]}",ui-monospace,Menlo,Consolas,monospace')
    heading = f'h1,h2,h3{{font-family:"{t["type.heading"]}",var(--sans)}}'
    return (f'\n/* style preset */\n:root{{{colours("light")};{fonts}}}\n'
            f'@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{{colours("dark")}}}}}\n'
            f':root[data-theme=dark]{{{colours("dark")}}}\n{heading}\n')


# ---------------------------------------------------------------- build

def build(src: pathlib.Path, out: pathlib.Path, style: str | None = None,
          title: str | None = None, back: tuple[str, str] | None = None) -> list[str]:
    """Write the site for the course in src into out and return the page names."""
    src, out = src.resolve(), out.resolve()
    if out == src or out in src.parents:
        sys.exit(f"{out}: the out folder cannot hold the course folder")
    if out.exists() and any(out.iterdir()) and not (out / MARKER).is_file():
        sys.exit(f"{out}: not empty and not a site this script built, so it is left alone")
    if (src / "data" / "course.json").is_file():
        return build_source(src, out, style, title, {}, back)
    with tempfile.TemporaryDirectory() as tmp:
        made = markdown_course.convert(src, pathlib.Path(tmp))
        return build_source(pathlib.Path(tmp), out, style or made["style"], title, made["files"], back)


def build_source(root: pathlib.Path, out: pathlib.Path, style: str | None,
                 title: str | None, files: dict[str, pathlib.Path],
                 back: tuple[str, str] | None = None) -> list[str]:
    course = Course(root, title)
    course.back = back
    pages = {f"{n}.html": front_page(course, n, root) for n in ("index", "contents")}
    for pid in course.reading_order():
        pages[course.slug(pid)] = lesson_page(course, pid)
    css = (HERE / "site.css").read_text(encoding="utf-8") + preset_css(style)
    if out.exists():                       # only now, when every page has rendered
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)
    (out / MARKER).write_text("", encoding="utf-8")
    (out / "assets" / "site.css").write_text(css, encoding="utf-8")
    shutil.copyfile(HERE / "site.js", out / "assets" / "site.js")
    for name, doc in pages.items():
        (out / name).write_text(doc, encoding="utf-8")
    for rel, path in files.items():          # pictures the Markdown points at
        (out / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, out / rel)
    return sorted(pages)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("course", type=pathlib.Path)
    p.add_argument("out", type=pathlib.Path)
    p.add_argument("--style", help="a preset name from styles/presets/ or a .yaml file")
    p.add_argument("--title", help="the name in the top bar")
    a = p.parse_args()
    if not a.course.is_dir():
        sys.exit(f"{a.course}: no such folder")
    names = build(a.course, a.out, a.style, a.title)
    print(f"built {len(names)} pages into {a.out}")


if __name__ == "__main__":
    main()
