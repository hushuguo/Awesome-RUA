"""Find arXiv candidates and prepare a change for human review."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET


API = "https://export.arxiv.org/api/query"
NAMESPACES = {
    "a": "http://www.w3.org/2005/Atom",
    "o": "http://a9.com/-/spec/opensearch/1.1/",
}
SEARCH_PHRASES = (
    "robot-use agent", "robot-use agents", "agentic robotics",
    "code as policy", "code as policies",
)
TOPIC = re.compile(
    r"\b(?:robot[- ]use[- ]agents?|agentic robotics|code[- ]as[- ]polic(?:y|ies))\b",
    re.IGNORECASE,
)
ARXIV_LINK = re.compile(r"https?://arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})(?:v\d+)?\b")
INDEX_START = "<!-- BEGIN PAPER INDEX -->\n"
INDEX_END = "<!-- END PAPER INDEX -->"
YEAR_HEADING = re.compile(r"(?m)^### (\d{4})$")
INBOX_HEADING = "#### arXiv updates"
TABLE_HEADER = (
    "| First submission | Paper | Contribution | Resources |\n"
    "| --- | --- | --- | --- |\n"
)
PAGE_SIZE = 100
MARKDOWN_ENTITIES = str.maketrans(
    {char: f"&#{ord(char)};" for char in "\\[]|`*_~"}
)


@dataclass(frozen=True)
class Paper:
    identifier: str
    submitted: datetime
    title: str

    @property
    def url(self):
        return f"https://arxiv.org/abs/{self.identifier}"

    def row(self):
        title = escape(self.title, quote=False).translate(MARKDOWN_ENTITIES)
        return f"| {self.submitted.date()} | [{title}]({self.url}) | — | — |"


def fetch_page(query, offset):
    params = urlencode({
        "search_query": query,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "start": offset,
        "max_results": PAGE_SIZE,
    })
    request = Request(f"{API}?{params}", headers={
        "User-Agent": "Awesome-RUA weekly scan (https://github.com/hushuguo/Awesome-RUA)",
    })
    for attempt in range(3):
        try:
            with urlopen(request, timeout=30) as response:
                return ET.fromstring(response.read())
        except HTTPError as error:
            if attempt == 2 or error.code not in (429, 500, 502, 503, 504):
                raise
            retry_after = error.headers.get("Retry-After", "")
            time.sleep(max(5 * 2**attempt, int(retry_after) if retry_after.isdecimal() else 0))
        except (URLError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(5 * 2**attempt)


def discover(start, end):
    terms = " OR ".join(f'{field}:"{phrase}"' for phrase in SEARCH_PHRASES for field in ("ti", "abs"))
    dates = f"[{start:%Y%m%d%H%M} TO {end:%Y%m%d%H%M}]"
    query = f"cat:cs.RO AND ({terms}) AND submittedDate:{dates}"
    offset = 0
    while True:
        feed = fetch_page(query, offset)
        entries = feed.findall("a:entry", NAMESPACES)
        total_text = feed.findtext("o:totalResults", namespaces=NAMESPACES)
        if total_text is None or not total_text.isdecimal():
            raise ValueError("arXiv returned a feed without a valid result count.")
        total = int(total_text)
        if not entries and offset < total:
            raise ValueError(f"arXiv returned an incomplete page at offset {offset}.")
        for entry in entries:
            identifier = ARXIV_LINK.fullmatch(entry.findtext("a:id", "", NAMESPACES))
            if not identifier:
                raise ValueError("arXiv returned an error or an unexpected entry ID.")
            submitted = datetime.fromisoformat(entry.findtext("a:published", "", NAMESPACES))
            title = " ".join(entry.findtext("a:title", "", NAMESPACES).split())
            abstract = " ".join(entry.findtext("a:summary", "", NAMESPACES).split())
            if start <= submitted <= end and title and TOPIC.search(f"{title} {abstract}"):
                yield Paper(identifier[1], submitted, title)
        offset += len(entries)
        if offset >= total:
            return
        time.sleep(3)


def add_rows(index, papers):
    by_year = defaultdict(list)
    for paper in papers:
        by_year[paper.submitted.year].append(paper.row())

    intro, *blocks = re.split(r"(?m)(?=^### \d{4}$)", index)
    sections = {}
    for block in blocks:
        heading = YEAR_HEADING.match(block)
        sections[int(heading[1])] = block[heading.end():]
    original_years = set(sections)

    table_start = f"{INBOX_HEADING}\n\n{TABLE_HEADER}"
    for year, rows in by_year.items():
        section = sections.get(year, "")
        table_at = section.find(table_start)
        if table_at == -1:
            if f"{INBOX_HEADING}\n" in section:
                raise ValueError(f"The arXiv updates table for {year} has an unexpected format.")
            section = "\n\n" + table_start + "\n".join(rows) + "\n\n" + section.lstrip("\n")
        else:
            start = table_at + len(table_start)
            current = re.match(r"(?:\| \d{4}-\d{2}-\d{2} \|[^\n]*\n)*", section[start:])
            combined = sorted(set(rows + current[0].splitlines()), reverse=True)
            section = section[:start] + "\n".join(combined) + "\n" + section[start + current.end():]
        sections[year] = section

    years = sorted(sections, reverse=True)
    if set(sections) != original_years:
        navigation = " · ".join(f"[{year}](#{year})" for year in years)
        intro = re.sub(r"(?m)^\[\d{4}\]\(#\d{4}\)(?: · \[\d{4}\]\(#\d{4}\))*$",
                       navigation, intro, count=1)
    return (intro + "".join(f"### {year}{sections[year]}" for year in years)).rstrip() + "\n"


def split_readme(readme):
    before, start, remainder = readme.partition(INDEX_START)
    index, end, after = remainder.partition(INDEX_END)
    if not start or not end:
        raise ValueError("README.md is missing its paper index markers.")
    return before + start, index, end + after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prior-prs", required=True, type=Path, help="JSON array of earlier PR bodies")
    parser.add_argument("--pr-body", required=True, type=Path)
    args = parser.parse_args()
    readme_path = Path("README.md")
    before, index, after = split_readme(readme_path.read_text(encoding="utf-8"))
    prior = json.loads(args.prior_prs.read_text(encoding="utf-8"))
    seen = set(ARXIV_LINK.findall(index + "\n" + "\n".join(prior)))
    end = datetime.now(timezone.utc).replace(second=0, microsecond=0)

    candidates = []
    for paper in discover(end - timedelta(days=14), end):
        if paper.identifier not in seen:
            candidates.append(paper)
            seen.add(paper.identifier)
    if not candidates:
        print("No new arXiv candidates.")
        return

    candidates.sort(key=lambda paper: (paper.submitted, paper.identifier), reverse=True)
    readme = before + add_rows(index, candidates) + "\n" + after
    readme_path.write_text(readme, encoding="utf-8", newline="\n")
    lines = [
        f"This scan found {len(candidates)} arXiv candidates in cs.RO over the past 14 days.",
        "",
        "Review each candidate in the temporary arXiv updates section in README.md. Verify its scope, title, and first-submission date.",
        "Remove out-of-scope papers. For each remaining paper, summarize its contribution and link to any author resources you can confirm.",
        "Move accepted papers into one matching topic when the year has topic sections. For a year without topics, place accepted papers under the year heading.",
        "Remove the temporary arXiv updates section and table when no candidates remain. Merge after the list has been reviewed.",
        "",
        *(f"- {paper.submitted.date()} · [arXiv:{paper.identifier}]({paper.url})" for paper in candidates),
    ]
    args.pr_body.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Proposed {len(candidates)} arXiv candidates.")


if __name__ == "__main__":
    main()
