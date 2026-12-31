"""Site build: budgets, one page per finished preset, link check and no model calls."""
import importlib.util
import io
import re
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build", ROOT / "site" / "build.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


def published():
    folder = ROOT / "site" / "content" / "presets"
    return sorted(p.stem for p in folder.glob("*.html") if site.read_content(p)[0].get("draft") != "yes")


class SiteBuild(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name) / "dist"

    def test_budgets(self):
        start = time.perf_counter()
        site.build(self.out)
        self.assertEqual(site.broken_links(self.out), [])
        self.assertLess(time.perf_counter() - start, 5.0)  # includes every example course site
        pages = list(self.out.glob("*.html"))
        self.assertEqual(len(pages), 1 + len(published()))
        # each preset page carries its chapter list, research notes and source links
        self.assertLess(sum(p.stat().st_size for p in self.out.iterdir() if p.is_file()), 200_000)

        for page in pages:
            markup = site.Page(page.read_text(encoding="utf-8"))
            images = {self.out / link for link in markup.links if link.startswith("art/")}
            if (ROOT / "site" / "art" / f"{page.stem.replace('index', 'home')}-390.webp").is_file():
                self.assertTrue(images, page.name)
            # Each responsive pair has one request. Count the larger candidate for the budget.
            largest = {}
            for image in images:
                name = image.stem.rsplit("-", 1)[0]
                largest[name] = max(largest.get(name, 0), image.stat().st_size)
            self.assertLess(sum(largest.values()), 300_000, page.name)

    def test_each_page_has_its_preset_colours(self):
        site.build(self.out)
        home = (self.out / "index.html").read_text(encoding="utf-8")
        self.assertIn('<a href="#examples">Course examples</a>', home.split("</nav>", 1)[0])
        for preset in (ROOT / "styles" / "presets").glob("*.yaml"):
            page = (self.out / f"{preset.stem}.html").read_text(encoding="utf-8")
            tokens = site.read_tokens(preset.stem)
            for key in ("light.accent", "dark.background"):
                self.assertIn(f"--{key.split('.')[1]}: {tokens[key]};", page)
            self.assertIn(f'data-density="{tokens["density"]}"', page)
            self.assertIn(f'class="preset-card" href="{preset.stem}.html"', home)
            self.assertIn('<a href="index.html#examples">Course examples</a>', page.split("</nav>", 1)[0])
            self.assertIn('<a href="index.html#examples">Back to course examples</a>', page)

    def test_home_shows_the_readme_install_commands(self):
        site.build(self.out)
        self.assertIn("./install.sh --dry-run", (self.out / "index.html").read_text(encoding="utf-8"))

    def test_draft_preset_pages_are_not_published(self):
        site.build(self.out)
        home = (self.out / "index.html").read_text(encoding="utf-8")
        for path in (ROOT / "site" / "content" / "presets").glob("*.html"):
            if site.read_content(path)[0].get("draft") == "yes":
                self.assertFalse((self.out / path.name).exists(), path.name)
                self.assertNotIn(f'href="{path.name}"', home)

    def test_home_request_budget(self):
        site.build(self.out)
        home = (self.out / "index.html").read_text(encoding="utf-8")
        # three stylesheets (fonts, shared, home); every picture below the cover loads only when scrolled to
        self.assertLessEqual(len(re.findall(r'<link rel="stylesheet"', home)), 3)
        self.assertEqual(home.count('fetchpriority="high"'), 1)
        self.assertEqual(home.count("<img "), home.count('loading="lazy"') + 1)

    def test_each_example_is_a_course_with_its_research(self):
        site.build(self.out)
        for name in published():
            page = (self.out / f"{name}.html").read_text(encoding="utf-8")
            self.assertIn("How it was built", page, name)
            chapters = len(list((ROOT / "examples" / name).glob("0*.md")))
            self.assertGreaterEqual(chapters, 3, name)
            for chapter in range(1, chapters + 1):
                self.assertTrue((self.out / name / f"chapter-{chapter}.html").is_file(), name)
                self.assertIn(f'href="{name}/chapter-{chapter}.html"', page)
            self.assertGreaterEqual(len(set(re.findall(r'href="https?://(?!fonts)[^"]+"', page))), 12, name)

    def test_every_course_page_links_back_to_the_gallery(self):
        site.build(self.out)
        link = 'href="../index.html#examples">Back to course examples</a>'
        for name in published():
            for page in (self.out / name).glob("*.html"):
                self.assertEqual(page.read_text(encoding="utf-8").count(link), 1, f"{name}/{page.name}")

    def test_every_example_lists_sources_for_each_chapter(self):
        with mock.patch("sys.stderr", new_callable=io.StringIO) as err:
            site.build(self.out)
        self.assertNotIn("no sources for chapter", err.getvalue())

    def test_broken_links_are_found(self):
        self.out.mkdir()
        (self.out / "index.html").write_text('<a href="gone.html">a</a><a href="#no">b</a><a id="x" href="#x">c</a>')
        self.assertEqual(site.broken_links(self.out),
                         ["index.html: broken link gone.html", "index.html: broken link #no"])

    def test_no_model_calls(self):
        source = (ROOT / "site" / "build.py").read_text(encoding="utf-8")
        for name in ("anthropic", "openai", "urllib", "requests", "subprocess"):
            self.assertNotIn(f"import {name}", source)


if __name__ == "__main__":
    unittest.main()
