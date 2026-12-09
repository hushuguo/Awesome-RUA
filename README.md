# Awesome RUA

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![CC0 1.0](https://img.shields.io/badge/license-CC0%201.0-lightgrey)](LICENSE)

A curated list of papers, research blogs, code, and benchmarks for robot-use agents (RUAs).

A robot-use agent uses a robot as a tool. It reads images, robot state, and execution feedback, then chooses its next action by calling a skill, writing code, or predicting a pose. This list focuses on the observation, decision, and feedback loop in manipulation. It also covers earlier work on skill selection, code as policy, and spatial constraints, as well as vision-language-action (VLA) models used inside an agent or as evaluation baselines. [Phillip Isola's introduction to robot-use agents](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html)

## Start here

| Question | Suggested reading |
| --- | --- |
| What does it mean to use a robot as a tool? | [Phillip Isola's essay](docs/blogs.md#robot-use-agents) |
| How did language models go from selecting skills to writing control programs? | [SayCan](docs/classics.md#saycan) · [Inner Monologue](docs/classics.md#inner-monologue) · [Code as Policies](docs/classics.md#code-as-policies) · [VoxPoser](docs/classics.md#voxposer) |
| How do robot-use agents adapt to feedback or learn to control robots? | [Agent as Policy](docs/classics.md#agent-as-policy) · [OpenRUA](docs/classics.md#openrua) · [PEAR](docs/classics.md#pear) |
| Where can I find papers, implementations, and benchmarks? | [Paper index](PAPERS.md) · [Benchmarks and code](docs/resources.md) |

## Recent updates

The first edition launched on **2026-12-09** and covers work from 2022 to 2026.

- **e2RUA** (December 7) pairs questions about model capabilities with bimanual execution in the same episode to identify gaps between understanding and action. [arXiv](https://arxiv.org/abs/2612.10501)
- **Fast-RUA** (December 3) uses 3D perception tools and post-training in simulation to reduce tool-call latency for a locally run model. [arXiv](https://arxiv.org/abs/2612.06021)
- **Agentic Policies: A Tutorial** (December 3) uses Push-T to show how observations, tools, and a runtime fit together in an agentic policy. [arXiv](https://arxiv.org/abs/2612.06301)

## Contents

- [Foundations and selected papers](docs/classics.md) explains each study's action interface, feedback loop, and experimental setting.
- [Blogs and technical reports](docs/blogs.md) covers research essays, experiments, and engineering write-ups.
- [Paper index](PAPERS.md) lists papers by their first arXiv submission year and groups 2026 entries by topic. [2026](PAPERS.md#2026) · [2025](PAPERS.md#2025) · [2024](PAPERS.md#2024) · [2023](PAPERS.md#2023) · [2022](PAPERS.md#2022)
- [Benchmarks and code](docs/resources.md) lists simulation and physical-robot benchmarks alongside open-source implementations.
- [Community impact](docs/community.md) tracks GitHub stars and forks, OpenAlex citation counts, and documented use in follow-up studies.

## Contributing and license

Contributions are welcome, including papers, code links, reproductions on physical robots, and evidence of follow-up use. See the [contributing guide](CONTRIBUTING.md).

The original notes and listings use [CC0 1.0](LICENSE). External papers, code, and images retain their own licenses.
