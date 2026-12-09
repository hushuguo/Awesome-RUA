# 评测与代码

[返回首页](../README.md) · [论文索引](../PAPERS.md) · [社区影响力](community.md)

## 评测基准

| 基准 | 评测设置 | 适合研究的问题 | 入口 |
| --- | --- | --- | --- |
| CaP-Bench / CaP-X | 可交互的操作仿真 | 改变感知和动作原语的抽象程度，以及代码执行反馈，对模型表现有什么影响？ | [论文](https://arxiv.org/abs/2603.22435) · [代码](https://github.com/capgym/cap-x) |
| RoboDojo | 42 个仿真任务、18 个真机任务 | 在统一协议下，策略怎样处理记忆、长程执行、精度和泛化？ | [论文](https://arxiv.org/abs/2607.04434) · [榜单](https://robodojo-benchmark.com/leaderboard) · [代码](https://github.com/RoboDojo-Benchmark/RoboDojo) |
| RoboLab-120 | 高保真操作仿真 | 受控场景扰动怎样影响视觉、程序和关系推理？ | [论文](https://arxiv.org/abs/2604.09860) · [项目](https://research.nvidia.com/labs/srl/projects/robolab/) |
| LIBERO / LIBERO-PRO | 桌面操作仿真 | 操作知识如何迁移？替换物体、改写指令、改变初始状态或环境后，性能怎样变化？ | [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO) · [LIBERO-PRO](https://github.com/Zxy-MLlab/LIBERO-PRO) |
| RoboCasa365 | 厨房移动操作仿真 | 机器人能否在新布局或任务组合中完成日常操作？ | [论文](https://arxiv.org/abs/2603.04356) · [项目](https://robocasa.ai/) |
| MolmoSpaces | 室内导航与操作仿真 | 场景布局、物体及任务变化怎样影响长尾泛化？ | [论文](https://arxiv.org/abs/2602.11337) · [项目](https://molmospaces.allen.ai/) |
| e2RUA | 24 个双臂操作任务与配对能力探针 | 正确识别、规划或定位之后，执行在哪一步失败？ | [论文](https://arxiv.org/abs/2612.10501) · [代码](https://github.com/roboquiz/roboquiz) |

引用评测结果时，记录基准版本、任务子集、试验次数、感知输入、可用工具和成功条件。实机结果同时记录人工协助情况。报告时延时，区分单次模型或工具调用和完整任务用时。

## 开源实现

| 实现 | 适合检查的部分 | 代码 |
| --- | --- | --- |
| Agentic Policies Tutorial | 从 Push-T 示例看观测怎样进入模型，工具怎样将决策交给控制器。 | [仓库](https://github.com/VT-Collab/agentic-tutorial) · [教程](https://agenticpolicies.org/) |
| OpenRUA | 在原生 ROS 2 工作区里检视 coding agent 与仿真机器人的交互。 | [仓库](https://github.com/terminalworld/OpenRUA) |
| uni-robot-agent | 在统一工具接口下比较开放权重模型和执行反馈。 | [仓库](https://github.com/Open-RUA/uni-robot-agent) |
| PEAR | 查看针对末端动作预测的仿真强化学习与评测实现。 | [仓库](https://github.com/mit-han-lab/pear) |
| Fast-RUA | 查看三维感知工具和减少推理延迟的后训练方案。 | [仓库](https://github.com/roboterax/Fast-RUA) |
| Hebbian Robot-Use Agents | 查看机器人工具调用、动作序列和硬件连接层的工程实现。 | [仓库](https://github.com/Hebbian-Robotics/rua) |

运行示例前，按仓库的许可及文档核对环境、模型权重、API、硬件和数据要求。
