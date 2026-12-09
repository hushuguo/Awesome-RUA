# Awesome RUA

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![CC0 1.0](https://img.shields.io/badge/license-CC0%201.0-lightgrey)](LICENSE)

Robot-Use Agents（RUA，机器人使用智能体）的中文阅读清单，收录论文、作者博客、代码和评测基准。

RUA 把机器人当作可操作的工具。智能体读取图像、机器人状态和执行反馈，通过技能调用、生成代码或预测位姿来决定下一步动作。这里关注操作任务中的观察、决策和反馈循环，也收录技能选择、代码策略和空间约束等早期工作。VLA（视觉语言动作模型）作为 agent 的执行组件或评测对照时，也在收录范围内。概念出处见 [Phillip Isola 的 Robot-use agents](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html)。

## 从哪里读起

| 你想了解的问题 | 阅读入口 |
| --- | --- |
| 为什么要把机器人当作工具？ | [Phillip Isola 的概念文章](docs/blogs.md#robot-use-agents) |
| 语言模型怎样从选技能发展到写控制程序？ | [SayCan](docs/classics.md#saycan) · [Inner Monologue](docs/classics.md#inner-monologue) · [Code as Policies](docs/classics.md#code-as-policies) · [VoxPoser](docs/classics.md#voxposer) |
| 今天的 RUA 怎样使用反馈，或者通过训练获得控制能力？ | [Agent as Policy](docs/classics.md#agent-as-policy) · [OpenRUA](docs/classics.md#openrua) · [PEAR](docs/classics.md#pear) |
| 想找论文、公开实现或评测环境？ | [论文索引](PAPERS.md) · [评测与代码](docs/resources.md) |

## 最近更新

**2026-12-09** 建立首版清单，覆盖 2022–2026 年。近期 arXiv 工作包括以下三篇。

- **e2RUA**（12 月 7 日）在同一双臂操作回合里配对能力探针和任务执行，观察模型理解对了却没做对的情况。[arXiv](https://arxiv.org/abs/2612.10501)
- **Fast-RUA**（12 月 3 日）用三维感知工具和仿真后训练降低本地模型调用工具的延迟。[arXiv](https://arxiv.org/abs/2612.06021)
- **Agentic Policies: A Tutorial**（12 月 3 日）用 Push-T 示例讲解代理策略的观测、工具和运行时。[arXiv](https://arxiv.org/abs/2612.06301)

## 目录

- [经典与代表作](docs/classics.md)逐篇解释动作接口、反馈如何回到决策环，以及实验结论适用的场景。
- [博客和技术报告](docs/blogs.md)提供概念、团队实验和工程复盘的单独导读。
- [论文索引](PAPERS.md)按首次 arXiv 提交年份归档，2026 年可继续按研究主题查找。[2026](PAPERS.md#2026) · [2025](PAPERS.md#2025) · [2024](PAPERS.md#2024) · [2023](PAPERS.md#2023) · [2022](PAPERS.md#2022)
- [评测与代码](docs/resources.md)汇总仿真、真机和入门实现。
- [社区影响力](docs/community.md)记录 GitHub Stars、Forks、OpenAlex 引用量和有出处的后续采用。

## 参考清单

- 借鉴更新记录、年份导航和论文入口的组织方式。[Awesome Time Series Papers](https://github.com/TSCenter/awesome-time-series-papers)
- 补充作者文章、社区项目、基准和论文线索。[Awesome Robot Use Agent](https://github.com/kairunwen/Awesome-Robot-Use-Agent)
- 对照推理期、蒸馏与强化学习方向的分类。[LambdaHumanoid 的 Awesome RUA](https://github.com/LambdaHumanoid/Awesome-RUA)
- 对照动作接口、执行反馈与评测维度。[Where Thought Meets the World](https://github.com/xiarunyang/awesome-Rua-Harness)

## 贡献与许可

欢迎补充论文、代码链接、真机复现和后续采用证据。条目格式、来源要求与核对方法见 [贡献指南](CONTRIBUTING.md)。

原创导读与清单采用 [CC0 1.0](LICENSE)。外部论文、代码与图片适用各自的许可。
