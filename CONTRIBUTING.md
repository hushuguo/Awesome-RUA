# Contributing

[Home](README.md)

A useful contribution can be a single link with a reason to read it. Tell the next reader what the work helps them understand, reproduce, or compare.

## Add a paper

You can suggest a paper through the [paper issue form](https://github.com/hushuguo/Awesome-RUA/issues/new?template=paper.yml) or submit a pull request.

1. Check for duplicates in the [README paper index](README.md#papers) by arXiv ID, DOI, or title.
2. Verify the title and date against arXiv, the proceedings, or the authors' project page. Use the first arXiv submission date and add the published version under Resources when available. For work published without an arXiv record, use the publication date and name the source in Resources.
3. Use one sentence to describe how the work handles observations, action interfaces, execution feedback, post-training, or evaluation. Insert the entry in reverse chronological order within its section.
4. Link to the authors' public code or project page. Use `—` when you have no verified resource to link. List code, model weights, data, and reproduction requirements separately where relevant.

For every reviewed entry, add or refresh the matching entry in `website/paper-summaries.zh.json`.
Use the versionless arXiv ID (or the paper URL if it has no arXiv ID), copy the exact
English catalog contribution into `en`, and put its concise Simplified Chinese translation
in `zh`. Keep the paper title unchanged. The Paper Explorer build checks completeness
and flags translations whose English source has changed.

Run `python -B scripts/check_catalog.py` from the repository root to check dates, duplicate paper links, table rows, and local documentation links.

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-03 | [Agentic Policies: A Tutorial](https://arxiv.org/abs/2612.06301) | Uses a Push-T example to show how to connect a language model to observations, tools, and a controller. | [Code](https://github.com/VT-Collab/agentic-tutorial) |

## Editorial review

- Say which part of the robot-use loop the work clarifies. For adjacent work, identify a specific interface, training step, or evaluation question it informs.
- Prefer the paper, proceedings, author project, or author repository. Keep a cited author result separate from a reproduction you ran. Do not infer code, data, or weights from a demo.
- When the setting matters, add a row to the [evidence guide](docs/evidence.md) with the catalog paper link, the reported setting, and one concrete comparison limit. Use `Simulation`, `Physical robot`, or `Simulation + Physical robot`. The Explorer reads that table, so it is normal for new papers to remain unannotated until a reviewer checks their evidence.
- Fix link, scope, and date issues before merging. Preserve the first arXiv submission date even if a revision or later venue is newer.

## Add reading notes or evidence of follow-up use

- For a selected paper, describe the inputs, decision interface, execution feedback, and experiment settings. [Foundations and selected papers](docs/classics.md)
- For a blog or technical report, provide the authors, date, original link, and a technical question the article helps answer. [Blogs and technical reports](docs/blogs.md)
- When updating a snapshot, record the collection date, fields, and sources. When adding an example of follow-up use, state which interface, benchmark, code, or data the later work used. [Community impact](docs/community.md)

## Share a reproduction

Record what you ran, the outcome, and one observation that would help someone repeat the run. The result can be a successful reproduction or a failure worth understanding. [Run record](docs/evaluation.md#record-a-run) · [Reproduction issue form](https://github.com/hushuguo/Awesome-RUA/issues/new?template=reproduction.yml)

## Review weekly arXiv candidates

The scan runs on Mondays at 09:23 Beijing time. It searches the last 14 days of arXiv's Robotics category for robot-use agents, agentic robotics, and code-as-policy terms. It skips IDs in the index and in recent PRs from the scan, including closed ones.

When the scan finds candidates, it opens a pull request with a temporary **arXiv updates** section under the matching year. Remove out-of-scope papers. Verify each remaining paper's title and first-submission date, summarize its contribution, and link to any author resources you can confirm.

After review, move each accepted paper into one matching topic section when that year has topics. If the year has no topic sections, place accepted papers under the year heading. Remove the temporary section and table when no candidates remain. Merge only after the candidate list has been reviewed.

To see the candidates without opening a pull request, run **Weekly arXiv scan** from the Actions tab with **Preview** enabled. [Workflow](.github/workflows/arxiv.yml)

## Paper Explorer

The [website](https://hushuguo.github.io/Awesome-RUA/) builds from the README on every push to `main`. The temporary **arXiv updates** tables are excluded. To add a paper, use one of the four research headings under 2026. Repeat the relevant heading when starting a new year. For older years with a single table, add the paper's arXiv ID (or publication URL) and area to `EARLY_AREAS` in [the builder](scripts/build_site.py). Use `ALIASES` there for short names that do not appear in the title or summary.

Run `python -B scripts/build_site.py` and then `python -m http.server 8000 --bind 127.0.0.1 --directory _site` to preview the site at [localhost](http://127.0.0.1:8000/). Only the contents of `_site` are published.

## Scope

The index covers work in which language or vision-language models take part in robot observation, action selection, and execution feedback. It also includes related foundations, training methods, open-source implementations, and benchmarks. arXiv preprints are eligible if their source and date can be checked. The notes highlight work for its technical contribution, documented use, and readability.

The first edition was checked on 2026-12-09 using arXiv, proceedings, and author project pages. Search terms included `robot-use agents`, `code as policies robotics`, and `robot-use agents benchmark harness`. Searches by benchmark and paper name supplied further entries. The paper index lists the years and topics covered.
