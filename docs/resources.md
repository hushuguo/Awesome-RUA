# Benchmarks and code

[Home](../README.md) · [Paper index](../README.md#papers) · [Community impact](community.md)

## Benchmarks

| Benchmark | Evaluation setting | Research question | Links |
| --- | --- | --- | --- |
| CaP-Bench / CaP-X | Interactive manipulation simulation | How do the level of abstraction in perception and action primitives and the feedback from running code affect performance? | [Paper](https://arxiv.org/abs/2603.22435) · [Code](https://github.com/capgym/cap-x) |
| RoboDojo | 42 simulated tasks and 18 physical-robot tasks | How does a policy handle memory, long-horizon execution, precision, and generalization under a common protocol? | [Paper](https://arxiv.org/abs/2607.04434) · [Leaderboard](https://robodojo-benchmark.com/leaderboard) · [Code](https://github.com/RoboDojo-Benchmark/RoboDojo) |
| RoboLab-120 | High-fidelity manipulation simulation | How do controlled scene changes affect visual, procedural, and relational reasoning? | [Paper](https://arxiv.org/abs/2604.09860) · [Project](https://research.nvidia.com/labs/srl/projects/robolab/) |
| LIBERO / LIBERO-PRO | Tabletop manipulation simulation | How do manipulation skills transfer? What happens when objects, instructions, initial states, or environments change? | [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO) · [LIBERO-PRO](https://github.com/Zxy-MLlab/LIBERO-PRO) |
| RoboCasa365 | Simulated mobile manipulation in kitchens | Can the robot complete household tasks in new layouts or task combinations? | [Paper](https://arxiv.org/abs/2603.04356) · [Project](https://robocasa.ai/) |
| MolmoSpaces | Indoor navigation and manipulation simulation | How do changes in layouts, objects, and tasks affect generalization to rare scenarios? | [Paper](https://arxiv.org/abs/2602.11337) · [Project](https://molmospaces.allen.ai/) |
| e2RUA | 24 bimanual manipulation tasks with paired capability probes | Where does execution fail when the model correctly recognizes, plans, or localizes? | [Paper](https://arxiv.org/abs/2612.10501) · [Code](https://github.com/roboquiz/roboquiz) |

When citing results, record the benchmark version, task subset, number of trials, perception inputs, available tools, and success criteria. For physical-robot results, record any human assistance. Report per-call latency and total task time separately.

## Open-source implementations

| Implementation | What to look at | Code |
| --- | --- | --- |
| Agentic Policies Tutorial | Use Push-T to see how the model receives observations and how the tools pass decisions to the controller. | [Repository](https://github.com/VT-Collab/agentic-tutorial) · [Tutorial](https://agenticpolicies.org/) |
| OpenRUA | Inspect how a coding agent interacts with a simulated robot through a native ROS 2 workspace. | [Repository](https://github.com/terminalworld/OpenRUA) |
| uni-robot-agent | Compare open-weight models and execution feedback through a shared tool interface. | [Repository](https://github.com/Open-RUA/uni-robot-agent) |
| PEAR | Inspect the simulation reinforcement learning and evaluation code for end-effector action prediction. | [Repository](https://github.com/mit-han-lab/pear) |
| Fast-RUA | Inspect the 3D perception tools and post-training setup used to reduce inference latency. | [Repository](https://github.com/roboterax/Fast-RUA) |
| Hebbian Robot-Use Agents | Inspect robot tool calls, action sequences, and the hardware interface. | [Repository](https://github.com/Hebbian-Robotics/rua) |

Before running an example, check the repository's license and its requirements for the environment, model weights, APIs, hardware, and data.
