# 社区影响力

[返回首页](../README.md) · [经典与代表作](classics.md) · [评测与代码](resources.md)

查看一项工作的使用情况时，可以结合正式引用、可查的后续实验和公开实现关注度。引用量受发表时间和数据库覆盖影响。Stars 表示仓库关注，Forks 包含各种分叉用途。两项 GitHub 数字都只对应具体仓库。对刚发布的预印本，优先记录开放资源和独立采用证据。

## 采用实例

- **CaP-Bench 进入原生 ROS 2 路线的评测。** OpenRUA 直接使用 CaP-Bench 测试零样本操作，与其在 LIBERO-PRO 上的评测一起报告。[CaP-X](https://arxiv.org/abs/2603.22435) · [OpenRUA](https://arxiv.org/abs/2610.02459)
- **RoboDojo 成为接口消融平台。** RoboProbe 在 RoboDojo 上测试通用模型直接生成动作。JustRUA 以官方接口为起点，继续分析观测历史、动作时长和场景几何。基准使用方式可追溯到各报告的设置与任务范围。[RoboDojo](https://arxiv.org/abs/2607.04434) · [RoboProbe](https://arxiv.org/abs/2609.24170) · [JustRUA](https://arxiv.org/abs/2611.16009)
- **LIBERO-PRO 用于两类泛化实验。** OpenRUA 用它评估现成 coding agent。PEAR 用它评估仿真后训练模型对任务变化的适应。两篇都报告了基于该基准的实验，便于追踪不同方法怎样定义泛化。[LIBERO-PRO](https://arxiv.org/abs/2510.03827) · [OpenRUA](https://arxiv.org/abs/2610.02459) · [PEAR](https://arxiv.org/abs/2611.18562)

## GitHub 快照

数据取自 GitHub REST API，采集于 **2026-12-09（北京时间）**。每行链接指向对应仓库或 API 响应。

| 仓库 | Stars | Forks | 来源 |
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

## OpenAlex 引用快照

**2026-12-09（北京时间）**读取各条目的 `cited_by_count`。使用对应 arXiv DOI 定位记录，Code as Policies 使用 ICRA DOI。同一作品的版本数值只取下列记录，每行链接提供可复查的作品 ID。

| 工作 | 引用量 | 来源 |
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
