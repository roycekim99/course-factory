"""The render step: a course folder in, a course site out."""
import io
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr
from html.parser import HTMLParser
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "render"))
import build  # noqa: E402

EXAMPLE = ROOT / "examples" / "git-basics"
# Budgets. Pages: index, contents, and per chapter the opening, 3 parts and the finish page.
PAGES = 12
BUILD_P95_SECONDS = 0.5          # about 0.03 s on a laptop; the room is for a busy CI runner
CONTENT_READS = 1                # each course file is read once
SOURCES_SPLITS = 1               # the Sources section is split by chapter once per build, not once per page


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.ids, self.details = [], [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "details":
            self.details.append(a)
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])


class Built(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / "site"
        cls.names = build.build(EXAMPLE, cls.out)
        cls.pages = {n: Page((cls.out / n).read_text(encoding="utf-8")) for n in cls.names}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_page_count(self):
        self.assertEqual(len(self.names), PAGES)

    def test_every_link_and_anchor_resolves(self):
        for name, page in self.pages.items():
            self.assertEqual(len(page.ids), len(set(page.ids)), f"{name}: an id is used twice")
            for link in page.links:
                if link.startswith(("http://", "https://")):
                    continue
                self.assertFalse(link.startswith("/"), f"{name}: {link} is not relative")
                path, _, frag = link.partition("#")
                path = path or name
                self.assertTrue((self.out / path).is_file(), f"{name}: {link}")
                if frag:
                    self.assertIn(frag, self.pages[path].ids, f"{name}: {link}")

    def test_answers_start_hidden(self):
        answers = [d for p in self.pages.values() for d in p.details if d.get("class") == "solution"]
        source = sum(f.read_text(encoding="utf-8").count("<details>") for f in EXAMPLE.glob("[0-9]*.md"))
        self.assertEqual(len(answers), source)
        self.assertEqual([d for d in answers if "open" in d], [])

    def test_layout_of_a_sub_chapter(self):
        text = (self.out / "1-2-the-staging-area-is-where-you-pick.html").read_text(encoding="utf-8")
        for part in ('class="sidebar"', 'id="graph"', 'class="graph-svg"', 'id="jump-list"', 'id="objectives"',
                     'id="sources"', 'id="theme-btn"', 'class="solution"'):
            self.assertIn(part, text)
        self.assertLess(text.index('id="objectives"'), text.index('id="sources"'))
        self.assertIn("data-theme=dark", (self.out / "assets" / "site.css").read_text(encoding="utf-8"))

    def test_mermaid_only_where_there_is_a_diagram(self):
        for name in self.names:
            text = (self.out / name).read_text(encoding="utf-8")
            self.assertEqual("mermaid.min.js" in text, '<pre class="mermaid">' in text, name)

    def test_course_source_builds_the_same_site(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, out = Path(tmp) / "src", Path(tmp) / "out"
            build.markdown_course.convert(EXAMPLE, src)
            self.assertEqual(build.build(src, out), self.names)


class Guards(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.course = self.tmp / "course"
        shutil.copytree(EXAMPLE, self.course)

    def test_leaves_a_folder_it_did_not_build(self):
        out = self.tmp / "mine"
        out.mkdir()
        (out / "notes.txt").write_text("keep")
        with self.assertRaises(SystemExit):
            build.build(self.course, out)
        self.assertEqual((out / "notes.txt").read_text(), "keep")
        for bad in (self.course, self.tmp):
            with self.assertRaises(SystemExit):
                build.build(self.course, bad)

    def test_builds_again_over_its_own_site(self):
        build.build(self.course, self.tmp / "out")
        self.assertEqual(len(build.build(self.course, self.tmp / "out")), PAGES)

    def test_markers_and_scripts_in_course_text_stay_text(self):
        chapter = self.course / "01-save-your-work.md"
        chapter.write_text(chapter.read_text() + "\nType `{{q:1}}` and {{n:git}} <script>x()</script> "
                           "[x](javascript:alert(1))\n")
        build.build(self.course, self.tmp / "out")
        text = "".join(p.read_text() for p in (self.tmp / "out").glob("1-*.html"))
        self.assertIn("&#123;&#123;n:git}}", text)
        self.assertNotIn("<script>x()", text)
        self.assertNotIn("javascript:", text)

    def test_style_preset_from_the_learner_brief(self):
        readme = self.course / "README.md"
        readme.write_text(readme.read_text().replace("## Learner brief\n", "## Learner brief\n\n- Style preset: finance\n"))
        build.build(self.course, self.tmp / "out")
        self.assertIn("/* style preset */", (self.tmp / "out" / "assets" / "site.css").read_text())
        build.build(self.course, self.tmp / "out", style="default")
        self.assertEqual((self.tmp / "out" / "assets" / "site.css").read_text(),
                         (ROOT / "render" / "site.css").read_text())

    def test_the_script_runs_from_an_installed_skill(self):
        skills = self.tmp / "skills"
        subprocess.run([str(ROOT / "install.sh"), "--target", str(skills)], check=True, capture_output=True)
        done = subprocess.run(["sh", str(skills / "course-builder" / "build-site.sh"), str(self.course),
                               str(self.tmp / "out"), "--style", "software"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)


class CourseText(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.course, self.out = self.tmp / "course", self.tmp / "out"
        shutil.copytree(EXAMPLE, self.course)

    def blocks(self, text):
        return build.markdown_course.Markdown(self.course, {}).blocks(text.split("\n"))

    def edit(self, name, old, new):
        file = self.course / name
        self.assertIn(old, file.read_text(encoding="utf-8"))
        file.write_text(file.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")

    def built(self, pattern="*.html"):
        build.build(self.course, self.out)
        return [p.read_text(encoding="utf-8") for p in self.out.glob(pattern)]

    def test_list_continuation_lines_keep_their_text(self):
        self.assertIn("first item wraps here", self.blocks("1. first item\n  wraps here"))
        nested = self.blocks("1. first\n  - sub")
        self.assertIn("<ul><li>sub</li></ul>", nested)

    def test_quick_jump_titles_are_escaped_once(self):
        self.edit("01-save-your-work.md", "## The project", "## What you'll save & commit")
        text = "".join(self.built("chapter-1.html"))
        self.assertIn(">What you&#x27;ll save &amp; commit</a>", text)
        self.assertNotIn("&amp;#x27;", text)
        self.assertNotIn("&amp;amp;", text)

    def test_sources_are_at_the_bottom_of_the_pages(self):
        self.edit("README.md", "### Chapter 2: Try an idea without breaking what works\n",
                  "### Chapter 2: Try an idea without breaking what works\n\n"
                  "- [Book](https://example.org/a_(b)) (chapter 2)\n")
        pages = [t for t in self.built() if 'id="sources"' in t]
        self.assertEqual(len(pages), PAGES - 1)          # all but the table of contents
        for text in pages:
            bottom = text[text.index('id="sources"'):]
            self.assertIn("From the Pro Git book.", bottom)
            self.assertIn("You need Git 2.28 or newer", bottom)
        bottom = (self.out / "chapter-2.html").read_text(encoding="utf-8")
        bottom = bottom[bottom.index('id="sources"'):]
        self.assertIn('href="https://example.org/a_(b)"', bottom)
        self.assertIn("(chapter 2)", bottom)

    def sources(self, name):
        text = (self.out / name).read_text(encoding="utf-8")
        return text[text.index('id="sources"'):] if 'id="sources"' in text else ""

    def test_a_chapter_page_shows_only_its_own_sources(self):
        build.build(self.course, self.out)
        first = ("Getting-Started-What-is-Git", "Git-Basics-Recording-Changes")
        second = ("Git-Branching-Branches-in-a-Nutshell", "Git-Branching-Basic-Branching-and-Merging")
        pages = {1: ["chapter-1.html", *(p.name for p in self.out.glob("1-*.html"))],
                 2: ["chapter-2.html", *(p.name for p in self.out.glob("2-*.html"))]}
        self.assertGreater(len(pages[1]), 1)
        self.assertGreater(len(pages[2]), 1)
        for num, mine, others in ((1, first, second), (2, second, first)):
            for name in pages[num]:
                bottom = self.sources(name)
                for link in mine:
                    self.assertIn(link, bottom, name)
                for link in others:
                    self.assertNotIn(link, bottom, name)
                self.assertNotIn("<h3>Chapter", bottom, name)
        overview = self.sources("index.html")
        for link in first + second:
            self.assertIn(link, overview)
        self.assertIn("Chapter 1: Save versions of your work", overview)

    def test_a_chapter_with_no_sources_of_its_own_shows_none(self):
        self.edit("README.md", "### Chapter 2: Try an idea without breaking what works\n", "### Further reading\n")
        build.build(self.course, self.out)
        self.assertIn("Getting-Started-What-is-Git", self.sources("chapter-1.html"))
        for name in ["chapter-2.html", *(p.name for p in self.out.glob("2-*.html"))]:
            self.assertEqual(self.sources(name), "", name)
        self.assertIn("Git-Branching-Branches-in-a-Nutshell", self.sources("index.html"))
        self.assertNotIn("Git-Branching-Branches-in-a-Nutshell", self.sources("chapter-1.html"))

    def warned(self, name):
        with redirect_stderr(io.StringIO()) as err:
            build.markdown_course.convert(self.course, self.tmp / name)
        return err.getvalue()

    def test_chapters_with_no_sources_are_named_in_one_line(self):
        self.assertEqual(self.warned("whole"), "")
        self.edit("README.md", "### Chapter 1:", "### Chapter One:")
        self.edit("README.md", "### Chapter 2:", "### Chapter 9:")
        self.assertEqual(self.warned("bare"), "README.md: no sources for chapter 1, 2; "
                                              "put their links under a '### Chapter N' heading\n")

    def test_learner_brief_stays_off_the_site(self):
        self.edit("README.md", "## Learner brief\n", "## Learner brief\n\n- Secret: zebra-7\n")
        text = "".join(self.built())
        for private in ("zebra-7", "Learner brief", "Who is learning"):
            self.assertNotIn(private, text)

    def test_empty_style_preset_line_is_no_preset(self):
        self.edit("README.md", "## Learner brief\n", "## Learner brief\n\n- Style preset:\n- Other: x\n")
        self.assertNotIn("/* style preset */", "".join(self.built()) + (self.out / "assets" / "site.css").read_text())

    def test_answer_after_the_summary_tag_stays_hidden(self):
        out = self.blocks("<details>\n<summary>Answer</summary> Because X.\n</details>")
        self.assertIn("<summary>Answer</summary><div><p>Because X.</p></div>", out)
        closed = self.blocks("<details>\n<summary>Answer</summary> Because X.</details>\n\nAfter")
        self.assertIn("<div><p>Because X.</p></div></details>\n<p>After</p>", closed)

    def test_table_right_after_text_is_a_table(self):
        out = self.blocks("Commands:\n| a | b |\n|---|---|\n| 1 | 2 |")
        self.assertIn("<p>Commands:</p>\n<table>", out)

    def test_only_a_paragraph_becomes_the_lede(self):
        chapter = self.course / "01-save-your-work.md"
        for block in ("### Head", "1. one", "* one", "> said", "~~~\ncode\n~~~", '<figure><img src="x.png"></figure>'):
            chapter.write_text(f"# Chapter 1: T\n\n## Part 1: P\n\n{block}\n", encoding="utf-8")
            text = "".join(build.markdown_course.chapter_pages(
                build.markdown_course.Markdown(self.course, {}),
                {"num": 1, "title": "T", "file": chapter.name, "build": ""}, "")[0].values())
            self.assertIn('"lede": ""', text.split("<!-- meta ")[-1], block)
            self.assertIn(self.blocks(block), text, block)

    def test_files_in_raw_html_are_copied(self):
        (self.course / "pic one.png").write_bytes(b"png")
        self.edit("01-save-your-work.md", "## The whole picture\n",
                  '## The whole picture\n\n<img src="pic one.png" alt="p">\n')
        self.assertIn('src="files/pic%20one.png"', "".join(self.built("chapter-1.html")))
        self.assertTrue((self.out / "files" / "pic one.png").is_file())

    def test_other_spellings_of_course_links_go_to_the_pages(self):
        (self.course / "sub").mkdir()
        self.edit("01-save-your-work.md", "## The whole picture\n",
                  "## The whole picture\n\n[a](./README.md) [b](sub/../README.md#x) [c](%52EADME.md) "
                  "[d](./02-try-an-idea.md)\n")
        self.edit("README.md", "(02-try-an-idea.md)", "(./02%2Dtry-an-idea.md)")
        text = "".join(self.built("chapter-1.html"))
        for link in ('href="index.html">a<', 'href="index.html#x">b<', 'href="index.html">c<',
                     'href="chapter-2.html">d<'):
            self.assertIn(link, text)
        self.assertFalse((self.out / "files").exists())

    def test_percent_encoded_paths_find_their_files(self):
        (self.course / "pic two.png").write_bytes(b"png")
        self.edit("01-save-your-work.md", "## The whole picture\n",
                  "## The whole picture\n\n![p](pic%20two.png)\n")
        self.assertIn('src="files/pic%20two.png"', "".join(self.built("chapter-1.html")))
        self.assertTrue((self.out / "files" / "pic two.png").is_file())

    def test_style_preset_path_keeps_its_leading_dots(self):
        readme = self.course / "README.md"
        text = readme.read_text(encoding="utf-8")
        for n, line in enumerate(("./mine.yaml", "`../x.yaml`.", "`finance.`")):
            readme.write_text(text.replace("## Learner brief\n", f"## Learner brief\n\n- Style preset: {line}\n"),
                              encoding="utf-8")
            made = build.markdown_course.convert(self.course, self.tmp / str(n))
            self.assertEqual(made["style"], ("./mine.yaml", "../x.yaml", "finance")[n])


class Metrics(unittest.TestCase):
    def test_build_stays_inside_its_budget(self):
        reads, times = {}, []
        real = Path.read_text

        def read(path, *args, **kwargs):
            reads[path] = reads.get(path, 0) + 1
            return real(path, *args, **kwargs)

        def no(*args, **kwargs):
            raise AssertionError("the render step makes no network calls and starts no programs")

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(socket.socket, "connect", no), \
                mock.patch.object(subprocess, "Popen", no):
            for i in range(20):
                start = time.perf_counter()
                build.build(EXAMPLE, Path(tmp) / str(i))
                times.append(time.perf_counter() - start)
            split = mock.Mock(wraps=build.markdown_course.chapter_sources)
            with mock.patch.object(Path, "read_text", read), \
                    mock.patch.object(build.markdown_course, "chapter_sources", split):
                names = build.build(EXAMPLE, Path(tmp) / "counted")
            # a learner's own course has no link out to the public gallery
            self.assertNotIn("Back to course examples", (Path(tmp) / "counted" / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(split.call_count, SOURCES_SPLITS)
        times.sort()
        p50, p95 = times[9], times[18]
        print(f"\nrender git-basics: {len(names)} pages, p50 {p50 * 1000:.0f} ms, p95 {p95 * 1000:.0f} ms")
        self.assertEqual(len(names), PAGES)
        self.assertLess(p95, BUILD_P95_SECONDS)
        chapter_reads = [n for p, n in reads.items() if p.suffix in (".md", ".html")]
        self.assertEqual(max(chapter_reads), CONTENT_READS)


if __name__ == "__main__":
    unittest.main()
