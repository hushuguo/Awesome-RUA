import re
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from build_site import AREAS, ROOT, build, catalog, evidence_catalog, link, render_paper, summary_catalog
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

    def test_chinese_interface_keeps_english_paper_content_and_stable_filter_keys(self):
        with TemporaryDirectory() as tmp:
            build(Path(tmp))
            page = (Path(tmp) / "index.html").read_text(encoding="utf-8")
            self.assertIn('<html lang="en">', page)
            self.assertIn('id="language" lang="zh-CN"', page)
            self.assertIn('data-zh-label="搜索论文"', page)
            self.assertIn('data-zh="后训练与蒸馏">Post-training and distillation', page)
            self.assertIn('<option value="physical" data-zh="真机">Physical robot</option>', page)
            self.assertIn('<h2 lang="en">', page)
            self.assertEqual(page.count(' data-summary>'), len(catalog(self.readme)))
            asset = re.search(r'src="./(site\.[a-f0-9]+\.js)"', page)
            self.assertTrue((Path(tmp) / asset[1]).is_file())

    def test_chinese_summary_rejects_missing_and_outdated_translations(self):
        papers = catalog(self.readme)
        key = papers[0][5]
        translations = json.loads((ROOT / "website/paper-summaries.zh.json").read_text(encoding="utf-8"))
        original = translations.pop(key)
        with self.assertRaisesRegex(ValueError, "missing"):
            summary_catalog(json.dumps(translations), papers)
        translations[key] = {**original, "en": "Old summary"}
        with self.assertRaisesRegex(ValueError, "needs review"):
            summary_catalog(json.dumps(translations), papers)

    def test_evidence_supports_multiple_settings_and_does_not_guess(self):
        papers = catalog(self.readme)
        guide = (ROOT / "docs/evidence.md").read_text(encoding="utf-8")
        evidence = evidence_catalog(guide, papers)
        contact = next(paper for paper in papers if paper[5] == "2611.29377")
        self.assertIn('data-evidence="simulation physical"', render_paper(contact, evidence[contact[5]]))
        self.assertIn('data-evidence=""', render_paper(contact))
        self.assertLess(len(evidence), len(papers))

    def test_evidence_rejects_duplicate_or_unreviewed_entries(self):
        papers = catalog(self.readme)
        row = "| Simulation | [Tutorial](https://arxiv.org/abs/2612.06301) | A worked example. |"
        for guide in (row + "\n" + row, row.replace("2612.06301", "2612.99999")):
            with self.assertRaisesRegex(ValueError, "unique reviewed paper"):
                evidence_catalog(guide, papers)
        with self.assertRaisesRegex(ValueError, "Invalid evidence setting"):
            evidence_catalog(row.replace("Simulation", "Made up"), papers)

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
