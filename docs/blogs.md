# 博客和技术报告

[返回首页](../README.md) · [经典与代表作](classics.md)

## Robot-use agents

*Phillip Isola · 2026-09-07 · 观点文章*

Isola 用 computer-use agent 类比机器人使用。通用模型可以通过传感接口观察机器人，通过动作接口影响环境。沿着这个类比读下去，可以追问哪些决策适合交给通用模型，以及控制延迟、部署环境和可靠性会如何限制它。适合先读这篇，再看 OpenRUA 和直接输出位姿的实验。[作者原文](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html)

## Robots That Write Their Own Code

*Google Research · 2022-11-02 · 作者技术博客*

文章用短小的操作示例解释 Code as Policies 如何从语言指令生成 Python 程序。阅读时留意程序里的 API、几何关系和分支。它们能帮你找到策略出错的位置，也能让你看清示例中哪些能力由机器人软件提供。[作者原文](https://research.google/blog/robots-that-write-their-own-code/) · [论文解读](classics.md#code-as-policies)

## Claude plays robotics

*Anthropic · 2026-07-09 · 研究博客*

团队比较了直接控制、生成控制器、监督预训练策略和辅助训练等做法，涉及操作、四足与人形控制。阅读图表时按机器人形态和接口对照，同时单独看允许在推理时暂停的仿真和真实 Go2 的探索。两种环境对动作时序的约束不同。[作者原文](https://www.anthropic.com/research/claude-plays-robotics)

## What Is a Robot-Use Agent

*Zhaoyang Chu · 2026-10-01 · 作者技术博客*

文章把 OpenRUA 的设计落实到 ROS 2 的话题、服务、动作与文件操作。阅读时可沿一次交互追踪三件事：模型怎样读取观测、怎样测量空间关系、怎样把反馈写入控制程序。联系论文的仿真设置，你可以看到原生栈向模型提供了哪些能力。[作者原文](https://openrua.sh/blog/what-is-a-robot-use-agent) · [论文解读](classics.md#openrua)

## Astranomy

*NVIDIA Seattle Robotics Lab · 2026-10-14 · 技术报告*

团队让同一基座模型依次充当直接动作生成器、在持久上下文中工作的代理，以及调用机器人策略的监督者。推荐把 RoboLab-120 上的任务成功率、单次推理延迟和每次成功的 API 成本并排读。三者对应同一系统在完成效果、响应速度和预算下的不同表现。[作者报告](https://research.nvidia.com/labs/srl/projects/astranomy/)

## Accelerating Robot-Use Agents

*Agent as Policy 团队 · 工程复盘*

作者复盘如何用批量执行、可复用测量工具和场景状态复用减少反复等待模型。读延迟拆解时，区分模型本身的响应时间与整条任务完成时间。将几个小步骤批成一轮有机会缩短任务用时，也会改变 agent 重新观测场景的时机。[作者原文](https://jill0001.github.io/blog/accelerating-robot-use-agents/) · [Agent as Policy 解读](classics.md#agent-as-policy)
