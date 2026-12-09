# Community impact

[Home](../README.md) · [Foundations and selected papers](classics.md) · [Benchmarks and code](resources.md)

Look at citations, documented use in follow-up experiments, and activity around public implementations. Citation counts depend on publication age and database coverage. Stars reflect interest in a repository, and forks can have many uses. For recent preprints, open resources and independent use are often the first evidence available.

## Use in follow-up studies

- **OpenCaP re-evaluates CaP-X.** The audit runs 21 open-weight models at several interface levels and tracks silent failures and minimal program repairs. The public repository includes its reproduction procedure. [OpenCaP](https://arxiv.org/abs/2612.02930) · [Reproduction guide](https://github.com/forall-labs/OpenCaP/blob/main/docs/REPRODUCE.md)
- **Predictive Code Worlds uses ASPIRE as a baseline.** The study compares its executable task-state models with ASPIRE under the same open-weight backbone on LIBERO-PRO. [ASPIRE](https://arxiv.org/abs/2607.00272) · [Predictive Code Worlds](https://arxiv.org/abs/2611.36808)

- **CaP-Bench for native ROS 2 evaluation.** OpenRUA uses CaP-Bench to test zero-shot manipulation and reports those results alongside its LIBERO-PRO evaluation. [CaP-X](https://arxiv.org/abs/2603.22435) · [OpenRUA](https://arxiv.org/abs/2610.02459)
- **RoboDojo for action-interface ablations.** RoboProbe uses RoboDojo to test whether a general-purpose model can generate actions directly. JustRUA starts with the official interface and varies observation history, action duration, and scene geometry. Check each report for its experiment settings and task coverage. [RoboDojo](https://arxiv.org/abs/2607.04434) · [RoboProbe](https://arxiv.org/abs/2609.24170) · [JustRUA](https://arxiv.org/abs/2611.16009)
- **LIBERO-PRO for two approaches to generalization.** OpenRUA evaluates an off-the-shelf coding agent, while PEAR uses the same benchmark to test how simulation post-training helps a model adapt to task changes. The reports show how each approach defines and measures generalization. [LIBERO-PRO](https://arxiv.org/abs/2510.03827) · [OpenRUA](https://arxiv.org/abs/2610.02459) · [PEAR](https://arxiv.org/abs/2611.18562)

## GitHub snapshot

Counts were collected from the GitHub REST API on **2026-12-09 (Beijing time)**. Each row links to the repository and its API record.

| Repository | Stars | Forks | Source |
| --- | ---: | ---: | --- |
| [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO) | 2,602 | 535 | [API](https://api.github.com/repos/Lifelong-Robot-Learning/LIBERO) |
| [PEAR](https://github.com/mit-han-lab/pear) | 1,240 | 74 | [API](https://api.github.com/repos/mit-han-lab/pear) |
| [ReKep](https://github.com/huangwl18/ReKep) | 1,002 | 102 | [API](https://api.github.com/repos/huangwl18/ReKep) |
| [RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo) | 992 | 151 | [API](https://api.github.com/repos/RoboDojo-Benchmark/RoboDojo) |
| [CaP-X](https://github.com/capgym/cap-x) | 968 | 142 | [API](https://api.github.com/repos/capgym/cap-x) |
| [uni-robot-agent](https://github.com/Open-RUA/uni-robot-agent) | 635 | 49 | [API](https://api.github.com/repos/Open-RUA/uni-robot-agent) |
| [LIBERO-PRO](https://github.com/Zxy-MLlab/LIBERO-PRO) | 376 | 31 | [API](https://api.github.com/repos/Zxy-MLlab/LIBERO-PRO) |
| [Fast-RUA](https://github.com/roboterax/Fast-RUA) | 332 | 11 | [API](https://api.github.com/repos/roboterax/Fast-RUA) |
| [Hebbian Robot-Use Agents](https://github.com/Hebbian-Robotics/rua) | 139 | 19 | [API](https://api.github.com/repos/Hebbian-Robotics/rua) |
| [OpenRUA](https://github.com/terminalworld/OpenRUA) | 96 | 3 | [API](https://api.github.com/repos/terminalworld/OpenRUA) |
| [Agent as Policy](https://github.com/agent-as-policy-2026/agent-as-policy) | 66 | 4 | [API](https://api.github.com/repos/agent-as-policy-2026/agent-as-policy) |

## OpenAlex citation snapshot

The citation counts are the OpenAlex `cited_by_count` values collected on **2026-12-09 (Beijing time)**. Records were matched by arXiv DOI, except Code as Policies, which uses its ICRA DOI. Each count comes from the linked OpenAlex record.

| Work | Citations | Source |
| --- | ---: | --- |
| SayCan | 4,222 | [OpenAlex](https://openalex.org/W4224912544) |
| Code as Policies | 2,815 | [OpenAlex](https://openalex.org/W4383097638) |
| Inner Monologue | 2,018 | [OpenAlex](https://openalex.org/W4285428875) |
| VoxPoser | 1,494 | [OpenAlex](https://openalex.org/W4384264726) |
| ReKep | 608 | [OpenAlex](https://openalex.org/W4402955063) |
| CaP-X | 271 | [OpenAlex](https://openalex.org/W7140328093) |
| Agent as Policy | 65 | [OpenAlex](https://openalex.org/W7212839358) |
| OpenRUA | 32 | [OpenAlex](https://openalex.org/W7220456246) |
| PEAR | 14 | [OpenAlex](https://openalex.org/W7234258891) |
