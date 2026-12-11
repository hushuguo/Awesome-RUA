"""Build the static GitHub Pages site from the reviewed README tables."""

import html
from pathlib import Path
import re
import shutil
from urllib.parse import urljoin, urlsplit

from check_arxiv import ARXIV_LINK, INBOX_HEADING, YEAR_HEADING, split_readme
from check_catalog import LINK, ROOT, check_papers


REPO = "https://github.com/hushuguo/Awesome-RUA"
AREAS = {
    "Inference and execution feedback": "inference",
    "Post-training and distillation": "training",
    "Benchmarks and system comparisons": "benchmarks",
    "Surveys and tutorials": "surveys",
}
# Before the index had topical subsections, papers were grouped by year alone.
EARLY_AREAS = {
    "2510.03827": "benchmarks", "2502.05485": "inference", "2501.04268": "training",
    "2409.01652": "inference", "2402.16117": "training", "2402.14623": "benchmarks",
    "2401.12202": "inference", "2307.06135": "inference", "2307.05973": "inference",
    "2306.03310": "benchmarks", "2209.11302": "inference", "2209.07753": "inference",
    "2207.05608": "inference", "2204.01691": "inference", "2201.07207": "inference",
}
ALIASES = {
    "2204.01691": "SayCan", "2209.07753": "CaP", "2612.02930": "OpenCaP",
    "2609.24170": "RoboProbe", "2611.18562": "PEAR", "2611.40769": "TakeOver-520",
    "2610.28259": "GPT-GEAR", "2612.04330": "StageCraft", "2611.01560": "uni-robot-agent",
}


def catalog(readme):
    total, errors = check_papers(readme)
    if errors:
        raise ValueError("\n".join(errors))
    section = None
    papers = []
    pending = 0
    for line in split_readme(readme)[1].splitlines():
        if YEAR_HEADING.fullmatch(line):
            section = None
        elif line.startswith("#### "):
            section = line[5:]
        elif re.match(r"^\| \d{4}-", line):
            if section == INBOX_HEADING[5:]:
                pending += 1
                continue
            date, ref, summary, resources = [
                html.unescape(s.strip().replace(r"\|", "|"))
                for s in re.split(r"(?<!\\)\|", line)[1:-1]
            ]
            title, url = LINK.fullmatch(ref).groups()
            match = ARXIV_LINK.search(url)
            key = match[1] if match else url
            area = AREAS.get(section) if section else EARLY_AREAS.get(key)
            if not area:
                raise ValueError(f"Assign a research area to {title} in README.md or EARLY_AREAS.")
            papers.append((date, title, url, summary, LINK.findall(resources), key, area))
    if len(papers) + pending != total or not papers:
        raise ValueError("The site must include every reviewed paper.")
    return sorted(papers, key=lambda p: p[0], reverse=True)


EVIDENCE = {
    "Simulation": ("simulation",),
    "Physical robot": ("physical",),
    "Simulation + Physical robot": ("simulation", "physical"),
}


def evidence_catalog(guide, papers):
    """Load editor-reviewed annotations without guessing from titles or links."""
    keys = {paper[5] for paper in papers}
    result = {}
    for line in guide.splitlines():
        if not line.startswith("|") or line.startswith(("| ---", "| Setting |")):
            continue
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) != 3 or not all(cells) or not line.endswith("|"):
            raise ValueError("Evidence rows need a setting, paper and comparison note.")
        setting, reference, _ = cells
        ref = LINK.fullmatch(reference)
        if setting not in EVIDENCE or not ref:
            raise ValueError(f"Invalid evidence setting or paper link: {line}")
        target = ref[2]
        match = ARXIV_LINK.search(target)
        key = match[1] if match else target
        if key not in keys or key in result:
            raise ValueError(f"Evidence must reference a unique reviewed paper: {key}")
        result[key] = (setting, EVIDENCE[setting])
    if not result:
        raise ValueError("The evidence guide has no annotations.")
    return result


def link(label, url, icon):
    url = urljoin(REPO + "/blob/main/", url)
    if urlsplit(url).scheme not in {"http", "https"}:
        raise ValueError(f"Unsafe resource link: {url}")
    return (f'<a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">'
            f'<svg aria-hidden="true"><use href="#{icon}"/></svg>{html.escape(label)}</a>')


def render_paper(paper, evidence=None):
    date, title, url, summary, resources, key, area = paper
    links = [link("Paper", url, "file")]
    has_code = False
    for label, target in resources:
        code = label.lower() in {"code", "core code"}
        has_code |= code
        icon = "code-icon" if code else "book" if label == "Reading notes" else "external"
        links.append(link(label, target, icon))
    alias = html.escape(f"{key} {ALIASES.get(key, '')}")
    name = next(k for k, v in AREAS.items() if v == area)
    setting, tags = evidence or ("", ())
    badge = f'<span class="evidence-label">{html.escape(setting)}</span>' if tags else ""
    return f"""<article data-area="{area}" data-code="{int(has_code)}" data-search="{alias}" data-evidence="{' '.join(tags)}">
      <div class="meta"><time datetime="{date}">{date}</time><span class="tag">{name}</span>{badge}</div>
      <h2><a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">{html.escape(title)}</a></h2>
      <p>{html.escape(summary)}</p><div class="links">{' '.join(links)}</div>
    </article>"""


def build(destination):
    papers = catalog((ROOT / "README.md").read_text(encoding="utf-8"))
    evidence = evidence_catalog((ROOT / "docs/evidence.md").read_text(encoding="utf-8"), papers)
    years = sorted({p[0][:4] for p in papers}, reverse=True)
    template = (ROOT / "website/index.html").read_text(encoding="utf-8")
    filters = "".join(
        f'<button type="button" data-area="{key}" aria-pressed="false">'
        f'<span>{label}</span><small>{sum(p[-1] == key for p in papers)}</small></button>'
        for label, key in AREAS.items()
    )
    year_buttons = "".join(
        f'<button type="button" data-year="{year}" aria-pressed="false">{year}</button>'
        for year in years
    )
    cards = "\n".join(render_paper(paper, evidence.get(paper[5])) for paper in papers)
    page = (template.replace("{{count}}", str(len(papers))).replace("{{years}}", year_buttons)
            .replace("{{areas}}", filters).replace("{{papers}}", cards))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "index.html").write_text(page, encoding="utf-8")
    for file in ["site.css", "site.js", "mark.svg"]:
        shutil.copyfile(ROOT / "website" / file, destination / file)
    shutil.copyfile(ROOT / "assets/rua-workbench-agent.jpg", destination / "workbench.jpg")
    print(f"Built {len(papers)} papers for {years[-1]}–{years[0]} in {destination}")


if __name__ == "__main__":
    build(ROOT / "_site")
