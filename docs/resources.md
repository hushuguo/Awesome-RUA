# Benchmarks and code

[Home](../README.md) · [Workbench](workbench.md) · [Paper index](../README.md#papers) · [Evaluation guide](evaluation.md)

| Start with | Good first stop |
| --- | --- |
| A browser | Read the Push-T loop and inspect one published failure trace. [Workbench](workbench.md) |
| A simulator | Pick a benchmark that matches your question, then try one episode with its reference configuration. [Benchmark finder](#benchmarks) · [Evaluation guide](evaluation.md) |
| The robot interface | Inspect how OpenRUA and Kinex represent observations, device commands, and reusable skills. [Implementations](#open-source-implementations) |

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
| RoboEscape | Simulated single-room and multi-room tasks | Can an agent explore, combine clues, and operate mechanisms across interdependent steps? | [Paper](https://arxiv.org/abs/2612.02012) · [Code](https://github.com/FudanCVL/RoboEscape) |
| RoboMite | Sequences of manipulation tasks with cross-task dependencies | Can later tasks use observations and action outcomes from earlier turns? | [Paper](https://arxiv.org/abs/2611.37041) |
| TakeOver-520 | Recorded policy failures across three simulation suites | Can a tool-using agent recover from a known failure state? | [Paper](https://arxiv.org/abs/2611.40769) · [Benchmark details](https://github.com/yzliu84/RoboVerify#benchmarks) |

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
| Kinex | Inspect the ROS 2 device APIs and the separation between execution and reusable skills. | [Repository](https://github.com/stacx-lab/kinex) · [Docs](https://kinex-agent.org/docs/) |
| ASPIRE | Trace how execution logs lead to program repairs and a reusable skill library. | [Repository](https://github.com/NVlabs/ASPIRE) · [Project](https://research.nvidia.com/labs/gear/aspire/) |
| Playful Agentic Robot Learning (RATs) | Examine self-directed task selection and the evaluation of reusable skills. | [Repository](https://github.com/Playful-RATs/rats) · [Project](https://playful-rats.github.io/) |
| OpenCaP | Reproduce an audit of CaP-Bench with open-weight models and inspect examples of silent failures. | [Repository](https://github.com/forall-labs/OpenCaP) · [Reproduction guide](https://github.com/forall-labs/OpenCaP/blob/main/docs/REPRODUCE.md) |

Before running an example, check the repository's license and its requirements for the environment, model weights, APIs, hardware, and data.

### Compare implementations by interface

| Project | Interface or learning loop | Evidence to open first | A useful question |
| --- | --- | --- | --- |
| [Agentic Policies Tutorial](https://github.com/VT-Collab/agentic-tutorial) | Push-T observation and tool calls around a simulated controller. | [Tutorial](https://agenticpolicies.org/tutorial/) · [Reference script](https://github.com/VT-Collab/agentic-tutorial/blob/main/agentic_policy.py) | Which choices belong to the model, and which are fixed by the tool? |
| [OpenRUA](https://github.com/terminalworld/OpenRUA) | A coding agent reads and writes within a native ROS 2 workspace. | [Repository](https://github.com/terminalworld/OpenRUA) · [Paper](https://arxiv.org/abs/2610.02459) | Which sensors, commands, and documentation does the workspace expose? |
| [Kinex](https://github.com/stacx-lab/kinex) | ROS 2 device APIs with reusable skills and standalone control programs. | [Docs](https://kinex-agent.org/docs/) · [Repository](https://github.com/stacx-lab/kinex) | What is shared across robots, and what remains device-specific? |
| [PEAR](https://github.com/mit-han-lab/pear) | Simulation reinforcement learning for end-effector action prediction, followed by transfer evaluation. | [Repository](https://github.com/mit-han-lab/pear) · [Paper](https://arxiv.org/abs/2611.18562) | Which training conditions carry into the reported physical trials? |
| [ASPIRE](https://github.com/NVlabs/ASPIRE) | Execution traces guide program repair and retention of reusable skills. | [Repository](https://github.com/NVlabs/ASPIRE) · [Project](https://research.nvidia.com/labs/gear/aspire/) | Are repaired skills evaluated on new tasks or only on their source task? |
| [OpenCaP](https://github.com/forall-labs/OpenCaP) | A benchmark audit with released retry-loop records and reproduction instructions. | [Released data](https://github.com/forall-labs/OpenCaP/blob/main/paper/figures/data/silent_m1.json) · [Reproduction guide](https://github.com/forall-labs/OpenCaP/blob/main/docs/REPRODUCE.md) | Which failures are visible to the retry logic and which are silent? |

Descriptions here summarize the linked papers and author-maintained resources. This guide does not claim that every setup has been installed or run locally. Use each repository's own requirements and reproduction instructions to assess what you can reproduce.
