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
