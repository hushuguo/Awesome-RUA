# Evidence guide

[Home](../README.md) · [Paper Explorer](https://hushuguo.github.io/Awesome-RUA/) · [Evaluation guide](evaluation.md) · [Benchmarks and code](resources.md)

A project video, an evaluation in simulation, and a reported physical-robot experiment answer different questions. This guide records the setting for a small set of papers so readers can tell what was actually evaluated before comparing results.

- **Physical robot**: the source documents an experiment or demonstration on hardware. This includes demonstrations and does not imply a controlled benchmark.
- **Simulation**: the source documents a simulated experiment or an executable tutorial. Check the notes for which one.
- **Not annotated**: this guide has not recorded the setting for that paper. It does not mean the paper lacks experiments. Tags describe the selected source, not every experiment a paper contains.

## Selected evidence

| Setting | Paper | What to check before comparing |
| --- | --- | --- |
| Simulation | [Agentic Policies: A Tutorial](https://arxiv.org/abs/2612.06301) | A worked Push-T example shows what runs in the harness versus the model. Treat it as a tutorial, not a comparative benchmark. [Walkthrough](https://agenticpolicies.org/tutorial/) |
| Physical robot | [Code as Policies](https://arxiv.org/abs/2209.07753) | The authors show generated programs on physical robots, including tabletop manipulation. Check the perception and control APIs supplied to the model before comparing it with less structured agents. [Demonstrations](https://code-as-policies.github.io/) |
| Simulation | [OpenRUA](https://arxiv.org/abs/2610.02459) | CaP-Bench and LIBERO-PRO test a coding agent inside a native ROS 2 workspace. The simulation scores are not estimates of hardware performance. [Repository](https://github.com/terminalworld/OpenRUA) |
| Simulation + Physical robot | [Contact Harness](https://arxiv.org/abs/2611.29377) | The paper reports simulation comparisons as well as Rokae and Franka experiments using camera, force, and tactile evidence. Keep the simulation aggregate separate from the physical tasks. [Tasks and demos](https://ntumars.github.io/ContactHarness/) |
| Simulation | [OpenCaP](https://arxiv.org/abs/2612.02930) | Compare agents under the same API level and inspect silent failures separately from errors that trigger retry. A simulated sensor-only interface is not a real-robot test. [Reproduction guide](https://github.com/forall-labs/OpenCaP/blob/main/docs/REPRODUCE.md) |
| Simulation | [RoboVerify](https://arxiv.org/html/2611.40769#S4) | TakeOver-520 starts from recorded policy failures in three simulators. Use it to study recovery from the specified state, not online detection quality. The paper reports separate full-episode experiments. [Code](https://github.com/yzliu84/RoboVerify) |

These entries summarize author-reported evidence. A repository link does not establish that the experiment can be reproduced on another setup, and Awesome RUA has not rerun these experiments.
