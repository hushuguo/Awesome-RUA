import re
import unittest
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from build_site import AREAS, ROOT, build, catalog, link, render_paper
from check_arxiv import Paper, add_rows, split_readme


class ExplorerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_site_contains_all_reviewed_papers_and_local_assets(self):
        papers = catalog(self.readme)
        self.assertEqual({p[-1] for p in papers}, set(AREAS.values()))
        with TemporaryDirectory() as tmp:
            build(Path(tmp))
            page = (Path(tmp) / "index.html").read_text(encoding="utf-8")
            self.assertEqual(page.count("<article "), len(papers))
            self.assertNotIn("{{", page)
            ids = re.findall(r' id="([^"]+)"', page)
            self.assertEqual(len(ids), len(set(ids)), "Controls and icons need distinct IDs")
            for name in ("workbench.jpg", "mark.svg", "site.js", "site.css"):
                self.assertTrue((Path(tmp) / name).is_file())

    def test_candidates_never_appear_before_review(self):
        before, index, after = split_readme(self.readme)
        pending = [Paper(f"{year % 100}01.99999", datetime(year, 1, 3, tzinfo=timezone.utc),
                         "Candidate") for year in (2026, 2027)]
        self.assertEqual(catalog(before + add_rows(index, pending) + "\n" + after),
                         catalog(self.readme))

    def test_no_silent_loss_of_unclassified_papers(self):
        with self.assertRaisesRegex(ValueError, "research area"):
            catalog(self.readme.replace("#### Inference and execution feedback", "#### Unknown"))

    def test_escaped_text_and_resource_links(self):
        row = render_paper(("2024-01-01", "A < B", "https://example.org", "<script>",
                            [("Reading notes", "docs/classics.md#saycan"), ("Core code", "https://example.org/src")],
                            "2401.10011", "inference"))
        self.assertIn("A &lt; B", row)
        self.assertIn("&lt;script&gt;", row)
        self.assertIn('data-code="1"', row)
        self.assertIn("/blob/main/docs/classics.md#saycan", row)
        with self.assertRaises(ValueError):
            link("Bad", "javascript:alert", "file")
