import contextlib
from datetime import datetime, timezone
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import check_arxiv
from check_catalog import check_papers


PAPER_ID = "2401.12202"
ABSTRACT = f"https://arxiv.org/abs/{PAPER_ID}"
HTML = f"https://arxiv.org/html/{PAPER_ID}v1"


def catalog(*urls):
    rows = "".join(f"| 2024-01-22 | [A robotics paper]({url}) | Summary | — |\n" for url in urls)
    return (
        check_arxiv.INDEX_START
        + "### 2024\n\n"
        + check_arxiv.TABLE_HEADER
        + rows
        + check_arxiv.INDEX_END
        + "\n"
    )


class ArxivLinkTests(unittest.TestCase):
    def test_catalog_rejects_the_same_paper_in_abstract_and_html_form(self):
        count, errors = check_papers(catalog(ABSTRACT, HTML))

        self.assertEqual(count, 1)
        self.assertEqual(len(errors), 1)
        self.assertIn("duplicate paper link", errors[0])

    def test_catalog_keeps_distinct_paper_ids(self):
        pdf = "https://arxiv.org/pdf/2401.12203v2"
        self.assertEqual(check_papers(catalog(HTML, pdf)), (2, []))

    def test_scan_skips_a_paper_already_linked_in_html_form(self):
        paper = check_arxiv.Paper(
            PAPER_ID, datetime(2024, 1, 22, tzinfo=timezone.utc), "A robotics paper"
        )
        for readme, previous in (
            (catalog(HTML), []),
            (catalog(), [f"Previous candidate: [paper]({HTML})"]),
        ):
            with self.subTest(previous_pr=bool(previous)):
                with tempfile.TemporaryDirectory() as directory, contextlib.chdir(directory):
                    Path("README.md").write_text(readme, encoding="utf-8")
                    Path("prior.json").write_text(json.dumps(previous), encoding="utf-8")
                    args = ["check_arxiv", "--prior-prs", "prior.json", "--pr-body", "proposal.md"]
                    with (
                        patch("sys.argv", args),
                        patch.object(check_arxiv, "discover", return_value=[paper]),
                        contextlib.redirect_stdout(io.StringIO()),
                    ):
                        check_arxiv.main()

                    self.assertEqual(Path("README.md").read_text(encoding="utf-8"), readme)
                    self.assertFalse(Path("proposal.md").exists())

    def test_scan_recreates_a_missing_inbox_in_an_existing_year(self):
        index = "[2026](#2026)\n\n### 2026\n\n#### Inference and execution feedback\n\n"
        paper = check_arxiv.Paper(
            "2612.99999", datetime(2026, 12, 10, tzinfo=timezone.utc), "A new robotics paper"
        )

        updated = check_arxiv.add_rows(index, [paper])

        self.assertIn("#### arXiv updates", updated)
        self.assertIn("[A new robotics paper](https://arxiv.org/abs/2612.99999)", updated)
        self.assertIn("#### Inference and execution feedback", updated)

    def test_scan_adds_a_new_year_and_updates_year_navigation(self):
        index = "[2026](#2026)\n\n### 2026\n\n| First submission | Paper | Contribution | Resources |\n| --- | --- | --- | --- |\n"
        paper = check_arxiv.Paper(
            "2701.12345", datetime(2027, 1, 2, tzinfo=timezone.utc), "A cross-year robotics paper"
        )

        updated = check_arxiv.add_rows(index, [paper])

        self.assertIn("[2027](#2027) · [2026](#2026)", updated)
        self.assertLess(updated.index("### 2027"), updated.index("### 2026"))
        self.assertIn("#### arXiv updates", updated)
        self.assertIn("[A cross-year robotics paper](https://arxiv.org/abs/2701.12345)", updated)

    def test_pr_explains_topic_review_and_empty_inbox_cleanup(self):
        paper = check_arxiv.Paper(
            "2401.12203", datetime(2024, 1, 23, tzinfo=timezone.utc), "A robotics paper"
        )
        with tempfile.TemporaryDirectory() as directory, contextlib.chdir(directory):
            Path("README.md").write_text(catalog(), encoding="utf-8")
            Path("prior.json").write_text("[]", encoding="utf-8")
            args = ["check_arxiv", "--prior-prs", "prior.json", "--pr-body", "proposal.md"]
            with (
                patch("sys.argv", args),
                patch.object(check_arxiv, "discover", return_value=[paper]),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                check_arxiv.main()

            body = Path("proposal.md").read_text(encoding="utf-8")
            self.assertIn("Move accepted papers into one matching topic", body)
            self.assertIn("Remove the temporary arXiv updates section and table", body)
