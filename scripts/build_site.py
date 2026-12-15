"""Build the static GitHub Pages site from the reviewed README tables."""

import html
from hashlib import sha256
import json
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
AREA_ZH = {
    "inference": "推理与执行反馈", "training": "后训练与蒸馏",
    "benchmarks": "基准与系统对比", "surveys": "综述与教程",
}
RESOURCE_ZH = {
    "Paper": "论文", "Code": "代码", "Core code": "核心代码", "Project": "项目主页",
    "Project repository": "项目仓库", "Reading notes": "阅读笔记",
    "Leaderboard": "排行榜", "Code and data": "代码与数据", "Data": "数据",
    "Weights": "模型权重", "Harness code": "Harness 代码", "Serving runtime": "推理服务",
    "Video": "视频", "Dataset": "数据集", "Docs": "文档",
}
EVIDENCE_ZH = {
    "Simulation": "仿真", "Physical robot": "真机", "Simulation + Physical robot": "仿真与真机",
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
    zh = RESOURCE_ZH.get(label)
    localized = f'<span data-zh="{html.escape(zh)}">{html.escape(label)}</span>' if zh else html.escape(label)
    return (f'<a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">'
            f'<svg aria-hidden="true"><use href="#{icon}"/></svg>{localized}</a>')


def summary_catalog(raw, papers):
    """Require an up-to-date Chinese translation for every reviewed summary."""
    translations = json.loads(raw)
    keys = {paper[5] for paper in papers}
    if not isinstance(translations, dict) or set(translations) != keys:
        missing = keys - set(translations) if isinstance(translations, dict) else keys
        obsolete = set(translations) - keys if isinstance(translations, dict) else set()
        raise ValueError(f"Chinese summaries: missing {sorted(missing)}; obsolete {sorted(obsolete)}")
    for _, _, _, english, _, key, _ in papers:
        entry = translations[key]
        if (not isinstance(entry, dict) or entry.get("en") != english
                or not isinstance(entry.get("zh"), str) or not re.search(r"[一-鿿]", entry["zh"])):
            raise ValueError(f"Chinese summary needs review for {key}.")
    return {key: entry["zh"] for key, entry in translations.items()}


def render_paper(paper, evidence=None, summary_zh=None):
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
    badge = f'<span class="evidence-label" data-zh="{EVIDENCE_ZH[setting]}">{html.escape(setting)}</span>' if tags else ""
    localized = f' data-zh="{html.escape(summary_zh)}" data-summary' if summary_zh else ""
    return f"""<article data-area="{area}" data-code="{int(has_code)}" data-search="{alias}" data-evidence="{' '.join(tags)}">
      <div class="meta"><time datetime="{date}">{date}</time><span class="tag" data-zh="{AREA_ZH[area]}">{name}</span>{badge}</div>
      <h2 lang="en"><a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">{html.escape(title)}</a></h2>
      <p lang="en"{localized}>{html.escape(summary)}</p><div class="links">{' '.join(links)}</div>
    </article>"""


def build(destination):
    papers = catalog((ROOT / "README.md").read_text(encoding="utf-8"))
    evidence = evidence_catalog((ROOT / "docs/evidence.md").read_text(encoding="utf-8"), papers)
    summaries = summary_catalog(
        (ROOT / "website/paper-summaries.zh.json").read_text(encoding="utf-8"), papers
    )
    years = sorted({p[0][:4] for p in papers}, reverse=True)
    template = (ROOT / "website/index.html").read_text(encoding="utf-8")
    filters = "".join(
        f'<button type="button" data-area="{key}" aria-pressed="false">'
        f'<span data-zh="{AREA_ZH[key]}">{label}</span><small>{sum(p[-1] == key for p in papers)}</small></button>'
        for label, key in AREAS.items()
    )
    year_buttons = "".join(
        f'<button type="button" data-year="{year}" aria-pressed="false">{year}</button>'
        for year in years
    )
    cards = "\n".join(render_paper(paper, evidence.get(paper[5]), summaries[paper[5]]) for paper in papers)
    page = (template.replace("{{count}}", str(len(papers))).replace("{{years}}", year_buttons)
            .replace("{{areas}}", filters).replace("{{papers}}", cards))
    destination.mkdir(parents=True, exist_ok=True)
    script = (ROOT / "website/site.js").read_bytes()
    script_name = f"site.{sha256(script).hexdigest()[:12]}.js"
    (destination / script_name).write_bytes(script)
    (destination / "index.html").write_text(page.replace("./site.js", f"./{script_name}"), encoding="utf-8")
    for file in ["site.css", "site.js", "mark.svg"]:
        shutil.copyfile(ROOT / "website" / file, destination / file)
    shutil.copyfile(ROOT / "assets/rua-workbench-agent.jpg", destination / "workbench.jpg")
    print(f"Built {len(papers)} papers for {years[-1]}–{years[0]} in {destination}")


if __name__ == "__main__":
    build(ROOT / "_site")
