"""The render step: a course folder in, a course site out."""
import contextlib
import io
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unittest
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
            with mock.patch.object(Path, "read_text", read):
                names = build.build(EXAMPLE, Path(tmp) / "counted")
        times.sort()
        p50, p95 = times[9], times[18]
        print(f"\nrender git-basics: {len(names)} pages, p50 {p50 * 1000:.0f} ms, p95 {p95 * 1000:.0f} ms")
        self.assertEqual(len(names), PAGES)
        self.assertLess(p95, BUILD_P95_SECONDS)
        chapter_reads = [n for p, n in reads.items() if p.suffix in (".md", ".html")]
        self.assertEqual(max(chapter_reads), CONTENT_READS)


if __name__ == "__main__":
    unittest.main()
