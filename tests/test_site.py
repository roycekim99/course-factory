"""Site build: budgets, one page per finished preset, link check and no model calls."""
import importlib.util
import re
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build", ROOT / "site" / "build.py")
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


class SiteBuild(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name) / "dist"

    def test_budgets(self):
        start = time.perf_counter()
        site.build(self.out)
        self.assertEqual(site.broken_links(self.out), [])
        self.assertLess(time.perf_counter() - start, 2.0)
        pages = list(self.out.glob("*.html"))
        finished = [p for p in (ROOT / "site" / "content" / "presets").glob("*.html") if not site.read_content(p)[3]]
        self.assertEqual(len(pages), 1 + len(finished))
        self.assertLess(sum(p.stat().st_size for p in self.out.iterdir()), 40_000)

    def test_each_page_has_its_preset_colours(self):
        for preset in (ROOT / "styles" / "presets").glob("*.yaml"):
            page = site.render("Title", preset.stem, "", "")
            tokens = site.read_tokens(preset.stem)
            for key in ("light.accent", "dark.background"):
                self.assertIn(f"--{key.split('.')[1]}: {tokens[key]};", page)
            self.assertIn(f'data-density="{tokens["density"]}"', page)

    def test_home_shows_the_readme_install_commands(self):
        site.build(self.out)
        self.assertIn("./install.sh --dry-run", (self.out / "index.html").read_text(encoding="utf-8"))

    def test_draft_preset_pages_are_not_published(self):
        site.build(self.out)
        home = (self.out / "index.html").read_text(encoding="utf-8")
        for path in (ROOT / "site" / "content" / "presets").glob("*.html"):
            if site.read_content(path)[3]:
                self.assertFalse((self.out / path.name).exists(), path.name)
                self.assertNotIn(f'href="{path.name}"', home)

    def test_home_request_budget(self):
        site.build(self.out)
        home = (self.out / "index.html").read_text(encoding="utf-8")
        # the page itself, shared.css and the font stylesheet
        loaded = re.findall(r'<(?:link rel="stylesheet" href|script src|img src)="([^"]+)"', home)
        self.assertLessEqual(1 + len(loaded), 3, loaded)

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
