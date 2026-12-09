import re
import unittest
from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory

from build import build

ROOT = Path(__file__).resolve().parents[1]


class ReaderTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.site = self.folder / "site"

    def test_duplicate_headings_and_fenced_heading(self):
        source = self.folder / "notes.md"
        source.write_text("# Notes\n\n## 1. Index\n\n### Methods\n\n```java\n## demo<T>\n```\n\n### Methods\n\n## 2. Index")
        build(source, self.site)
        pages = sorted(self.site.glob("*.html"))
        self.assertEqual(len(pages), 3)
        chapter = next(page.read_text() for page in pages if "demo&lt;T&gt;" in page.read_text())
        self.assertIn("## demo&lt;T&gt;\n", chapter)
        ids = re.findall(r' id="([^"]+)"', chapter)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(2, len(re.findall(r'<h2 id="methods[^"]*">Methods</h2>', chapter)))

    def test_two_space_nested_lists(self):
        source = self.folder / "notes.md"
        source.write_text("# Notes\n\n## Lessons\n\n- Interfaces\n\n  - List\n\n  - Set")
        build(source, self.site)
        page = (self.site / "lessons.html").read_text()
        self.assertRegex(page, r'Interfaces(?:</p>)?\s*<ul>')

    def test_course_and_navigation(self):
        source = ROOT / "Collection-Framework.md"
        build(source, self.site)
        home = (self.site / "index.html").read_text()
        links = re.findall(r'<a class="chapter" href="([^"]+)">', home)
        self.assertEqual(7, len(links))
        self.assertIn("Start with Foundations", home)
        chapters = []
        for i, name in enumerate(links):
            page = (self.site / name).read_text()
            chapters.append(page)
            self.assertEqual(page.count("<h1>"), 1)
            self.assertIn('class="checkpoint"', page)
            self.assertEqual(page.count('aria-current="page"'), 1)
            for rel, j in [('prev', i - 1), ('next', i + 1)]:
                expected = [links[j]] if 0 <= j < len(links) else []
                self.assertEqual(re.findall(fr'rel="{rel}" href="([^"]+)"', page), expected)
            for anchor in re.findall(r'href="#([^"]+)"', page):
                self.assertIn(f'id="{anchor}"', page)
        all_html = '\n'.join(chapters)
        examples = re.findall(r'^```\w*\n(.*?)^```$', source.read_text(), re.M | re.S)
        self.assertEqual(len(examples), 22)
        self.assertEqual(examples, [unescape(x) for x in re.findall(r'<pre><code[^>]*>(.*?)</code></pre>', all_html, re.S)])
        self.assertIn("<th>Question</th>", chapters[0])
        self.assertIn("<td>How do I create one?</td>", chapters[0])
        for url in re.findall(r'\]\((https://[^)]+)\)', source.read_text()):
            self.assertIn(url, unescape(all_html))
