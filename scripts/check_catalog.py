"""Validate the README paper tables and local documentation links."""

from datetime import date
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from check_arxiv import ARXIV_LINK, INDEX_END, INDEX_START, TABLE_HEADER, YEAR_HEADING, split_readme


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[([^\[\]]+)\]\(([^()\s]+)\)")


def check_papers(readme):
    if readme.count(INDEX_START) != 1 or readme.count(INDEX_END) != 1:
        raise ValueError("README.md must contain exactly one paper index block.")
    before, index, _ = split_readme(readme)
    columns, separator = TABLE_HEADER.splitlines()
    year = None
    latest = None
    seen = {}
    errors = []
    for number, line in enumerate(index.splitlines(), before.count("\n") + 1):
        heading = YEAR_HEADING.fullmatch(line)
        if heading:
            year = int(heading[1])
        if not line.startswith("|") or line in (columns, separator):
            latest = None
            continue
        location = f"README.md:{number}"
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) != 4 or not line.endswith("|") or not all(cells):
            errors.append(f"{location}: use four nonempty paper table cells.")
            continue
        submitted, paper, _, _ = cells
        reference = LINK.fullmatch(paper)
        if not reference or urlsplit(reference[2]).scheme not in {"http", "https"}:
            errors.append(f"{location}: link the paper title to its arXiv or publication page.")
            continue
        try:
            day = date.fromisoformat(submitted)
            if day.isoformat() != submitted or day.year != year:
                raise ValueError
        except ValueError:
            errors.append(f"{location}: use a YYYY-MM-DD date in the matching year section.")
        else:
            if latest is not None and day > latest:
                errors.append(f"{location}: sort this table by date, newest first.")
            latest = day
        arxiv = ARXIV_LINK.search(reference[2])
        key = arxiv[1] if arxiv else reference[2]
        if key in seen:
            errors.append(f"{location}: duplicate paper link, first listed on line {seen[key]}.")
        else:
            seen[key] = number
    if not seen:
        errors.append("README.md: the paper index is empty.")
    return len(seen), errors


def check_links(root):
    paths = sorted([*root.glob("*.md"), *(root / "docs").rglob("*.md")])
    contents = {path: path.read_text(encoding="utf-8") for path in paths}
    anchors = {}
    for path, markdown in contents.items():
        headings = re.findall(r"^#{1,6} (.+)$", markdown, re.MULTILINE)
        anchors[path] = {re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in headings}

    errors = []
    for path, markdown in contents.items():
        for number, line in enumerate(markdown.splitlines(), 1):
            for _, link in LINK.findall(line):
                target = urlsplit(link)
                if target.scheme or target.netloc:
                    continue
                destination = (path.parent / unquote(target.path)).resolve() if target.path else path
                location = f"{path.relative_to(root)}:{number}"
                if not destination.is_file():
                    errors.append(f"{location}: missing linked file {link}.")
                elif destination in anchors and target.fragment and unquote(target.fragment) not in anchors[destination]:
                    errors.append(f"{location}: missing linked heading {link}.")
    return errors


def main():
    try:
        count, errors = check_papers((ROOT / "README.md").read_text(encoding="utf-8"))
    except ValueError as error:
        raise SystemExit(str(error)) from None
    errors.extend(check_links(ROOT))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {count} papers and local documentation links.")


if __name__ == "__main__":
    main()
