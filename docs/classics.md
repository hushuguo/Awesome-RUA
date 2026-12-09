# 经典与代表作

[返回首页](../README.md) · [完整论文索引](../PAPERS.md) · [社区影响力](community.md)

这九篇工作展示了不同的决策接口。可沿着固定技能、可执行程序、原生动作和后训练的顺序阅读。

## SayCan

**用语言选技能，用价值函数判断能否执行。** SayCan 给预定义技能两种评分。语言模型估计技能对当前任务是否有用，机器人学到的价值函数估计它在当前状态下是否可行。系统据此选一个技能执行，再为下一步评分。

读真机实验时，先看技能库和价值函数。它们界定了系统能做的动作和能判断的可行状态，也能帮助你区分语言规划错误与技能执行失败。选技能的接口可和后面的 Code as Policies 对照。后者允许模型组合调用、增加分支或计算具体参数。[arXiv](https://arxiv.org/abs/2204.01691) · [CoRL 论文集](https://proceedings.mlr.press/v205/ichter23a.html)

## Inner Monologue

**把执行结果送回同一个规划循环。** 作者将成功检测、场景描述和人类交互等信息改写成语言反馈，让模型在操作过程中持续更新计划。

阅读不同反馈设置的实验时，记录成功检测和场景描述分别从哪里来。两套系统都能生成合理的初始计划，后续表现仍可能取决于它们是否察觉机器人漏抓、物体移位或步骤尚未完成。[arXiv](https://arxiv.org/abs/2207.05608) · [CoRL 论文集](https://proceedings.mlr.press/v205/huang23c.html)

## Code as Policies

**让机器人策略成为可执行程序。** 给定少量语言指令与程序示例，模型把新任务翻译成 API 调用、几何计算、分支和循环。分层代码生成还允许模型递归定义未实现的函数。

读示例时，区分程序内部的传感反馈和模型再次被调用的时间点。前者可以在程序内快速运行，后者负责写入新的行为。已有检测器、控制原语及其坐标约定共同限定了生成策略的适用场景。[arXiv](https://arxiv.org/abs/2209.07753) · [项目](https://code-as-policies.github.io/) · [作者博客导读](blogs.md#robots-that-write-their-own-code)

## VoxPoser

**用空间价值图连接语言与运动规划。** 语言模型生成调用视觉接口的代码，将靠近、避开和姿态目标等语义约束表达为三维价值图。规划器再根据这些图求解末端轨迹。

读方法图时，追踪目标和障碍物如何从视觉观测变成三维代价。这样可以判断一次失败源于语言对空间关系的解释、视觉定位，还是轨迹求解。与 Code as Policies 连读，可以看到程序生成既可用于组合技能，也可用于定义连续运动的目标。[arXiv](https://arxiv.org/abs/2307.05973) · [项目](https://voxposer.github.io/)

## CaP-X

**用同一框架比较抽象层、执行反馈和测试时计算。** CaP-Gym 提供代码可交互的操控环境。CaP-Bench 改变感知输入、动作原语的抽象程度和互动设置，测试代理在不同条件下能完成多少任务。

读结果时，先核对模型得到了哪些感知与控制原语、每回合可以尝试几轮。作者报告手工抽象能显著影响成功率，也展示了多轮反馈与技能合成如何弥补部分差距。OpenRUA 后续使用 CaP-Bench 评估同一领域的原生接口路线，比较前仍需核对各自的评测配置。[ICML 2026 论文集](https://proceedings.mlr.press/v306/fu26u.html) · [arXiv](https://arxiv.org/abs/2603.22435) · [代码](https://github.com/capgym/cap-x) · [OpenRUA 论文](https://arxiv.org/abs/2610.02459)

## Agent as Policy

**通用 coding agent 在真机回合中编写并修改策略。** Agent as Policy 让模型读取场景、编写控制程序、发出动作，再根据实物反馈调整。论文展示了基于目标图像的积木搭建、双臂折叠等任务。

作者在八种任务配置中有七种报告至少 80% 的成功率，并单独研究了复用程序怎样缩短重复试验的用时。读这两组结果时，分别检查首次尝试与积累经验后的表现。两者对应部署初期和重复工作时的不同成本。[arXiv](https://arxiv.org/abs/2609.12541) · [项目](https://agent-as-policy-2026.github.io/) · [代码](https://github.com/agent-as-policy-2026/agent-as-policy)

## An Unexpected Robot Policy

**把通用模型直接接到低层动作接口。** RoboProbe 团队为三种语言模型提供视觉观测和同一动作后处理，在 RoboDojo 的 42 个仿真任务上比较。Astra 在依靠语义理解的任务中表现较好，在高精度、动态控制和复杂双臂协作中遇到瓶颈。

读结果时，区分每任务平均成功率、RoboDojo Score 与每任务试验次数。论文中 Astra 使用 2,100 次试验，其他模型的试验预算见原文。后来的 JustRUA 进一步改变观测历史、动作时长和几何输入，适合用来追问接口对结果的贡献。[arXiv](https://arxiv.org/abs/2609.24170) · [作者报告](https://roboprobe.org/blog/gpt-6-astra-eval/) · [JustRUA](https://arxiv.org/abs/2611.16009)

## OpenRUA

**把原生 ROS 2 工作区交给现成 coding agent。** 模型通过终端读取传感数据，按任务编写感知或控制客户端，并用执行反馈修改程序。作者在 CaP-Bench 和 LIBERO-PRO 等仿真评测中观察到模型主动生成闭环脚本。

读实验时，记录工作区提供的文档、可见传感器和底层控制接口。它们构成模型的操作条件。论文里的零样本结果可用于讨论仿真中的接口设计。真机部署还需要验证标定、接触反馈、时延和底层控制器。[arXiv](https://arxiv.org/abs/2610.02459) · [代码](https://github.com/terminalworld/OpenRUA) · [作者博客导读](blogs.md#what-is-a-robot-use-agent)

## PEAR

**用仿真强化学习训练能够输出末端位姿的推理模型。** PEAR 让开放权重模型根据观测推理，再生成下一次末端动作。作者用仿真奖励完成训练，在新任务和真机双臂上单独测试迁移。

论文报告仿真训练后的模型在该双臂真机试验上成功率为 60%，基座模型在同组试验中未成功。读结果时，把这一真机试验、LIBERO 学习曲线和 LIBERO-PRO 分布偏移实验分别看待。各自回答了迁移、训练收益和任务变化三个问题。[arXiv](https://arxiv.org/abs/2611.18562) · [作者项目页](https://mit-han-lab.github.io/pear-blog/) · [代码](https://github.com/mit-han-lab/pear)
