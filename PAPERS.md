# RUA 论文索引

[返回首页](README.md) · [经典与代表作](docs/classics.md) · [博客和技术报告](docs/blogs.md) · [社区影响力](docs/community.md)

[2026](#2026) · [2025](#2025) · [2024](#2024) · [2023](#2023) · [2022](#2022)

按 arXiv 首次提交日期归档。同一工作保留一条记录，正式发表入口在附加资料栏。简介概括作者报告的贡献。2022–2025 年条目收录方法前史与常用评测。

## 2026

### 推理期与执行反馈

| 首次提交 | 论文 | 贡献 | 附加资料 |
| --- | --- | --- | --- |
| 2026-12-03 | [Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents](https://arxiv.org/abs/2612.05002) | 用显式几何指令和动作验证缩小开放权重模型的决策空间。 | [代码](https://github.com/Harbara-Ai/ManipISA) |
| 2026-12-02 | [Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation](https://arxiv.org/abs/2612.04330) | StageCraft 重建与任务相关的三维场景，在可重置的环境里预演候选动作。 | [代码](https://github.com/yy-yi/StageCraft) |
| 2026-12-01 | [TouchMem: Improving Embodied Coding Agents with Tactile Memory](https://arxiv.org/abs/2612.01109) | 把接触记录压缩为可检索的触觉记忆，供后续代码生成使用。 | — |
| 2026-11-30 | [CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation](https://arxiv.org/abs/2611.40563) | 跟踪动作执行过程，并把可复用经验保留到后续尝试。 | — |
| 2026-11-26 | [LEAP: Lean as Policy for Verifiable Robot Control](https://arxiv.org/abs/2611.36564) | 用 Lean 表达动作约束，先求解与验证，再在仿真里执行。 | — |
| 2026-11-26 | [Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation](https://arxiv.org/abs/2611.35981) | 在同一个任务阶段内切换学习策略与代码执行，保留交接上下文。 | — |
| 2026-11-22 | [Contact Harness: Enabling VLM Agents to Perform Contact-Rich Manipulation](https://arxiv.org/abs/2611.29377) | 结合视觉、力和触觉反馈，评估接触密集任务中的调整能力。 | — |
| 2026-11-20 | [Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance](https://arxiv.org/abs/2611.27182) | 让 agent 编写运行监控条件，在环境出现扰动时中断并重新规划。 | [项目](https://umass-embodied-agi.github.io/TripwireAgent/) |
| 2026-11-12 | [ACE-CaP-0: Real-World Code-as-Policies in the Era of Experience](https://arxiv.org/abs/2611.16872) | 按需请求示范或使用仿真，把真机交互中学到的技能保留为可执行程序。 | — |
| 2026-11-01 | [Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560) | 给不同开放权重模型提供统一工具接口和执行反馈。 | [代码](https://github.com/Open-RUA/uni-robot-agent) |
| 2026-10-13 | [EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence](https://arxiv.org/abs/2610.18867) | 保存跨回合可调用的程序与经验，复用时保持基座模型权重固定。 | [项目](https://lab.einsia.ai/embodiedevo/) · [代码](https://github.com/Einsia/EmbodiedEvo) |
| 2026-10-01 | [OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies](https://arxiv.org/abs/2610.02459) | 给现成 coding agent 提供原生 ROS 2 工作区，在仿真中测试零样本操作。 | [代码](https://github.com/terminalworld/OpenRUA) · [解读](docs/classics.md#openrua) |
| 2026-09-24 | [Robo-Harness K1: Harnessing Robot-Use Agents via Perception Augmentation](https://arxiv.org/abs/2609.29389) | 把区域定位、深度测量和候选抓取作为感知工具，并探索由强模型轨迹进行蒸馏。 | — |
| 2026-09-11 | [Agent as Policy for Robotic Manipulation](https://arxiv.org/abs/2609.12541) | coding agent 按实物反馈修改控制代码，比较重复任务中的经验复用。 | [代码](https://github.com/agent-as-policy-2026/agent-as-policy) · [解读](docs/classics.md#agent-as-policy) |
| 2026-09-09 | [Show-Harness: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522) | 通过离散语义动作接口连接视觉语言模型与不同机器人，并测试零样本与微调两种设置。 | — |

### 后训练与蒸馏

| 首次提交 | 论文 | 贡献 | 附加资料 |
| --- | --- | --- | --- |
| 2026-12-03 | [Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021) | 用简短专家轨迹、三维感知工具和仿真强化学习降低推理延迟。 | [项目](https://roboterax.github.io/Fast-RUA/) · [代码](https://github.com/roboterax/Fast-RUA) |
| 2026-12-02 | [On-Policy Distillation for Compact VLM Planners in Physical Harnesses](https://arxiv.org/abs/2612.03077) | 从学生模型实际采到的交互轨迹蒸馏，覆盖其自身错误造成的状态。 | — |
| 2026-12-01 | [InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning](https://arxiv.org/abs/2612.04415) | 通过强化学习让高层规划器跟踪低层策略执行后的实际状态。 | — |
| 2026-11-19 | [EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL](https://arxiv.org/abs/2611.26196) | 从教师工具调用轨迹蒸馏，结合监督微调与结果奖励训练闭环 agent。 | — |
| 2026-11-13 | [Training Reasoning Models in Simulation to Natively Use Real Robots](https://arxiv.org/abs/2611.18562) | PEAR 在仿真中用强化学习训练开放权重模型输出末端位姿，再评估真机迁移。 | [代码](https://github.com/mit-han-lab/pear) · [解读](docs/classics.md#pear) |
| 2026-10-29 | [CaPtain: Post-Training Open Robot-Use Agents with a Physics Critic](https://arxiv.org/abs/2610.40799) | 用可访问仿真状态的物理 critic 分配多轮工具调用的训练信用，测试时移除 critic。 | [项目](https://waltstephen.github.io/captain/) |
| 2026-06-16 | [Guava: Distilling Frontier VLMs into a Compact Agent through a Robotic Manipulation Harness](https://arxiv.org/abs/2606.18363) | 在共享的操作接口中蒸馏强模型轨迹，并用强化学习改进小模型的工具使用。 | [代码](https://github.com/hdacnw/guava-release) |

### 基准与系统对照

| 首次提交 | 论文 | 贡献 | 附加资料 |
| --- | --- | --- | --- |
| 2026-12-07 | [e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501) | 在同一评测回合中配对视觉能力问题与双臂执行，定位理解和执行之间的差距。 | [项目](https://bbbbhua1.github.io/e2RUA-page/) · [代码](https://github.com/roboquiz/roboquiz) |
| 2026-11-25 | [Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778) | 在八套仿真基准上比较代理编排、代码结构和模型调用时机。 | [代码](https://github.com/google-research/x-as-policies) |
| 2026-11-23 | [Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness](https://arxiv.org/abs/2611.31201) | 对前沿模型直接用作策略时的提示、动作空间和工具调用做受控比较。 | [项目](https://dravenalg.github.io/projects/Embo-Harness/) |
| 2026-11-11 | [JustRUA: A Controlled Study of GPT-6 Robot-Use Agents](https://arxiv.org/abs/2611.16009) | 以 RoboDojo 官方接口为起点，拆解观测历史、动作时长和场景几何的贡献。 | [项目](https://zefanw.github.io/JustRUA/) |
| 2026-09-29 | [Systematically Exploring the Capabilities of GPT-6 Astra as Embodied Policies](https://arxiv.org/abs/2609.38537) | 在六类任务中比较直接动作、与学习策略协作和反馈适应。 | [项目](https://galaxygeneralrobotics.github.io/astra-policy/) |
| 2026-09-27 | [CodeActionBench: Evaluating Agentic Code-as-Policy for Embodied Manipulation](https://arxiv.org/abs/2609.33807) | 用 25 个操作任务评估通用多模态模型把视觉推理转成可执行代码的能力。 | — |
| 2026-09-21 | [An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond](https://arxiv.org/abs/2609.24170) | 对照三种语言模型在全部 42 个 RoboDojo 仿真任务中的直接控制表现。 | [作者报告](https://roboprobe.org/blog/gpt-6-astra-eval/) · [解读](docs/classics.md#an-unexpected-robot-policy) |
| 2026-07-05 | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) | 将仿真和真机任务纳入一套通用操作评测，覆盖精度、记忆和长程执行等维度。 | [项目](https://robodojo-benchmark.com/) · [代码](https://github.com/RoboDojo-Benchmark/RoboDojo) |
| 2026-04-10 | [RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860) | 通过可控场景扰动分析任务通用策略的视觉、程序和关系能力。 | [项目](https://research.nvidia.com/labs/srl/projects/robolab/) |
| 2026-03-23 | [CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](https://arxiv.org/abs/2603.22435) | CaP-Gym 提供交互环境，CaP-Bench 评估不同动作抽象与反馈设置。 | [ICML 2026](https://proceedings.mlr.press/v306/fu26u.html) · [代码](https://github.com/capgym/cap-x) · [解读](docs/classics.md#cap-x) |
| 2026-03-04 | [RoboCasa365: A Large-Scale Simulation Framework for Training and Benchmarking Generalist Robots](https://arxiv.org/abs/2603.04356) | 提供大规模厨房场景、日常任务和演示，支持移动操作评测。 | [项目](https://robocasa.ai/) |
| 2026-02-11 | [MolmoSpaces: A Large-Scale Open Ecosystem for Robot Navigation and Manipulation](https://arxiv.org/abs/2602.11337) | 提供室内场景及物体资产，支持导航与操作的规模化仿真。 | [项目](https://molmospaces.allen.ai/) |

### 综述与教程

| 首次提交 | 论文 | 贡献 | 附加资料 |
| --- | --- | --- | --- |
| 2026-12-04 | [Recursive Self-Improvement in Embodied Agents: What the Robot Experiments Show](https://arxiv.org/abs/2612.06775) | 梳理具身系统如何跨轮次改进策略、技能库和后续学习过程。 | — |
| 2026-12-03 | [Agentic Policies: A Tutorial](https://arxiv.org/abs/2612.06301) | 用 Push-T 示例解释如何连接语言模型、观测、工具和控制接口。 | [代码](https://github.com/VT-Collab/agentic-tutorial) |
| 2026-10-14 | [Towards Agentic Robots: Model, Data, Environment, and Harness](https://arxiv.org/abs/2610.20442) | 从模型、数据、环境和机器人交互系统四个层面梳理 agentic robotics。 | — |

## 2025

| 首次提交 | 论文 | 贡献 | 附加资料 |
| --- | --- | --- | --- |
| 2025-10-04 | [LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization](https://arxiv.org/abs/2510.03827) | 给 LIBERO 增加物体、初始状态、指令和环境扰动，用于检查分布偏移下的鲁棒性。 | [代码](https://github.com/Zxy-MLlab/LIBERO-PRO) |
| 2025-02-08 | [HAMSTER: Hierarchical Action Models For Open-World Robot Manipulation](https://arxiv.org/abs/2502.05485) | 把高层视觉语言模型的二维路径交给低层三维控制策略。 | [ICLR 2025](https://openreview.net/forum?id=h7aQxzKbq6) · [项目](https://hamster-robot.github.io/) |
| 2025-01-08 | [Robotic Programmer: Video Instructed Policy Code Generation for Robotic Manipulation](https://arxiv.org/abs/2501.04268) | 从野外视频合成策略代码训练数据，再将生成的程序用于操作任务。 | — |

## 2024

| 首次提交 | 论文 | 贡献 | 附加资料 |
| --- | --- | --- | --- |
| 2024-09-03 | [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652) | 生成时空关键点约束，交给优化器求解机械臂动作。 | [项目](https://rekep-robot.github.io/) · [代码](https://github.com/huangwl18/ReKep) |
| 2024-02-22 | [RoboScript: Code Generation for Free-Form Manipulation Tasks across Real and Simulation](https://arxiv.org/abs/2402.14623) | 用统一的 ROS 接口验证生成程序在仿真与不同机械臂上的可执行性。 | — |

## 2023

| 首次提交 | 论文 | 贡献 | 附加资料 |
| --- | --- | --- | --- |
| 2023-07-12 | [VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://arxiv.org/abs/2307.05973) | 组装三维价值图表达目标和避障约束，再据此求解轨迹。 | [项目](https://voxposer.github.io/) · [解读](docs/classics.md#voxposer) |
| 2023-06-05 | [LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) | 用仿真操作任务测量终身机器人学习中的知识迁移。 | [代码](https://github.com/Lifelong-Robot-Learning/LIBERO) |

## 2022

| 首次提交 | 论文 | 贡献 | 附加资料 |
| --- | --- | --- | --- |
| 2022-09-16 | [Code as Policies: Language Model Programs for Embodied Control](https://arxiv.org/abs/2209.07753) | 把自然语言任务转成可调用感知与控制 API 的程序。 | [ICRA 2023](https://doi.org/10.1109/ICRA48891.2023.10160591) · [项目](https://code-as-policies.github.io/) · [解读](docs/classics.md#code-as-policies) |
| 2022-07-12 | [Inner Monologue: Embodied Reasoning through Planning with Language Models](https://arxiv.org/abs/2207.05608) | 把场景描述、成功检测和人类反馈纳入在线规划。 | [CoRL 2022](https://proceedings.mlr.press/v205/huang23c.html) · [解读](docs/classics.md#inner-monologue) |
| 2022-04-04 | [Do As I Can, Not As I Say: Grounding Language in Robotic Affordances](https://arxiv.org/abs/2204.01691) | 将语言模型的技能相关性评分与技能可执行性评分结合起来。 | [CoRL 2022](https://proceedings.mlr.press/v205/ichter23a.html) · [解读](docs/classics.md#saycan) |
| 2022-01-18 | [Language Models as Zero-Shot Planners: Extracting Actionable Knowledge for Embodied Agents](https://arxiv.org/abs/2201.07207) | 用语言模型生成候选计划，再映射到虚拟环境中可执行的动作。 | — |
