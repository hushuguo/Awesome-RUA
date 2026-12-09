# Awesome RUA

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![CC0 1.0](https://img.shields.io/badge/license-CC0%201.0-lightgrey)](LICENSE)

A curated list of papers, research blogs, code, and benchmarks for robot-use agents (RUAs).

A robot-use agent uses a robot as a tool. It reads images, robot state, and execution feedback, then chooses its next action by calling a skill, writing code, or predicting a pose. This list focuses on the observation, decision, and feedback loop in manipulation. It also covers earlier work on skill selection, code as policy, and spatial constraints, as well as vision-language-action (VLA) models used inside an agent or as evaluation baselines. [Phillip Isola's introduction to robot-use agents](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html)

## Recent updates

- **2026-12-09** Added 11 papers on task planning, skill reuse, and evaluation. [Evaluation guide](docs/evaluation.md)
- **2026-12-09** Added 13 papers from the first weekly arXiv scan. [arXiv updates](#arxiv-updates)
- **2026-12-09** Launched the paper index with work from 2022 to 2026.

### Reading highlights

- **e2RUA** (December 7) pairs questions about model capabilities with bimanual execution in the same episode to identify gaps between understanding and action. [arXiv](https://arxiv.org/abs/2612.10501)
- **Fast-RUA** (December 3) uses 3D perception tools and post-training in simulation to reduce tool-call latency for a locally run model. [arXiv](https://arxiv.org/abs/2612.06021)
- **Agentic Policies: A Tutorial** (December 3) uses Push-T to show how observations, tools, and a runtime fit together in an agentic policy. [arXiv](https://arxiv.org/abs/2612.06301)

## Contents

- [Papers](#papers) by year, with topic tables for 2026.
- [Start here](#start-here) for a reading path through the field.
- [Foundations and selected papers](docs/classics.md) explains each study's action interface, feedback loop, and experimental setting.
- [Blogs and technical reports](docs/blogs.md) covers research essays, experiments, and engineering write-ups.
- [Benchmarks and code](docs/resources.md) lists simulation and physical-robot benchmarks alongside open-source implementations.
- [Evaluation guide](docs/evaluation.md) covers benchmark selection, comparable runs, and reporting.
- [Community impact](docs/community.md) tracks GitHub stars and forks, OpenAlex citation counts, and documented use in follow-up studies.
- [Contributing and license](#contributing-and-license)

## Start here

| Question | Suggested reading |
| --- | --- |
| What does it mean to use a robot as a tool? | [Phillip Isola's essay](docs/blogs.md#robot-use-agents) |
| How did language models go from selecting skills to writing control programs? | [SayCan](docs/classics.md#saycan) · [Inner Monologue](docs/classics.md#inner-monologue) · [Code as Policies](docs/classics.md#code-as-policies) · [VoxPoser](docs/classics.md#voxposer) |
| How do robot-use agents adapt to feedback or learn to control robots? | [Agent as Policy](docs/classics.md#agent-as-policy) · [OpenRUA](docs/classics.md#openrua) · [PEAR](docs/classics.md#pear) |
| What can a robot carry over to the next task? | [ASPIRE](docs/classics.md#aspire) · [When skill improvements stop compounding](docs/classics.md#when-skill-improvements-stop-compounding) |
| Where can I find papers, implementations, and benchmarks? | [Paper index](#papers) · [Benchmarks and code](docs/resources.md) |

## Papers

<!-- BEGIN PAPER INDEX -->

[2026](#2026) · [2025](#2025) · [2024](#2024) · [2023](#2023) · [2022](#2022)

Papers are listed by their first arXiv submission date. Each work has one entry, with a publication link under Resources when available. The summaries describe the authors' reported contributions. Entries from 2022 to 2025 cover earlier methods and widely used benchmarks.

### 2026

[arXiv updates](#arxiv-updates) · [Inference and execution feedback](#inference-and-execution-feedback) · [Post-training and distillation](#post-training-and-distillation) · [Benchmarks and system comparisons](#benchmarks-and-system-comparisons) · [Surveys and tutorials](#surveys-and-tutorials)

#### arXiv updates

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-08 | [FlashRUA: Fast and Safe Robot-Use Agents via Action--Stop Decoupling](https://arxiv.org/abs/2612.13580) | Separates motion execution from visual stop monitoring so a coding agent can reuse short action programs and interrupt them when needed. | — |
| 2026-12-08 | [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) | Uses execution feedback to refine a coding agent's instructions and tools with fixed model weights, then packages them as reusable skills. | [Project](https://robota-ai.github.io/robota-rsi/) |
| 2026-12-08 | [Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448) | Connects coding agents to robots through ROS 2 and turns interaction experience into reusable skills or standalone control programs. | [Project](https://kinex-agent.org/) · [Code](https://github.com/stacx-lab/kinex) |
| 2026-12-07 | [ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | Converts tactile images into compact physical states that a vision-language model or generated policy can use during manipulation. | — |
| 2026-12-04 | [Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics](https://arxiv.org/abs/2612.06920) | Uses simulated bicycle riding to isolate the effect of control deadlines and compare direct model control, generated controllers, and a PPO policy. | [Project](https://by-crux.github.io/thinking-faster/) · [Code](https://github.com/By-Crux/thinking-faster) |
| 2026-12-04 | [SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860) | Lets a vision-language model specify motion objectives and constraints, then revise them when local adjustments no longer improve execution. | — |
| 2026-12-02 | [What Does the Success Rate Hide? Auditing Open-Weight Code-as-Policy Benchmarks for Deployment](https://arxiv.org/abs/2612.02930) | Tests 21 open-weight models and shows how privileged observations, silent failures, and evaluation bugs complicate the interpretation of code-as-policy success rates. | [Project](https://forall-labs.github.io/OpenCaP/) · [Code](https://github.com/forall-labs/OpenCaP) |
| 2026-12-01 | [Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://arxiv.org/abs/2612.02557) | Trains open-weight agents to predict end-effector actions using simulation reinforcement learning and distillation, then evaluates transfer to physical robots. | [Project](https://molinx.com/research/neso/) · [Code](https://github.com/molinx-ai/Neso) |
| 2026-12-01 | [RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents](https://arxiv.org/abs/2612.02012) | Generates simulated escape rooms and validates their solutions through symbolic planning and physical simulation to assess long-horizon robot use. | [Project](https://fudancvl.github.io/robotics/roboescape/) · [Code](https://github.com/FudanCVL/RoboEscape) |
| 2026-11-30 | [RoboVerify: A Self-Verification Framework for Agentic Robotics](https://arxiv.org/abs/2611.40769) | Uses geometric evidence to verify candidate actions when a tool-using agent takes over after a learned manipulation policy fails. | [Project](https://roboverify.github.io/) · [Code](https://github.com/yzliu84/RoboVerify) · [Reading notes](docs/classics.md#roboverify) |
| 2026-11-28 | [Code as Tactile Supervisor: Grounding Robot Agents with Demonstration Priors and Tactile Supervision](https://arxiv.org/abs/2611.38632) | Compiles a manipulation plan from a human demonstration into a local program that uses tactile feedback to monitor contact and adjust motion. | [Project](https://iairplane.github.io/tactile_agent_page/) |
| 2026-11-27 | [RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies](https://arxiv.org/abs/2611.37041) | Tests multi-turn manipulation tasks where later actions depend on observations, outcomes, or user preferences learned in earlier turns. | — |
| 2026-11-27 | [Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents](https://arxiv.org/abs/2611.36808) | Has a coding agent build an executable task model that predicts subgoal outcomes and helps detect failures and recover during execution. | — |

#### Inference and execution feedback

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-03 | [Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents](https://arxiv.org/abs/2612.05002) | Uses explicit geometric instructions and action verification to narrow the choices available to open-weight robot agents. | [Code](https://github.com/Harbara-Ai/ManipISA) |
| 2026-12-02 | [Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation](https://arxiv.org/abs/2612.04330) | StageCraft reconstructs a task-relevant 3D scene and rehearses candidate motions in a resettable environment. | [Code](https://github.com/yy-yi/StageCraft) |
| 2026-12-01 | [TouchMem: Improving Embodied Coding Agents with Tactile Memory](https://arxiv.org/abs/2612.01109) | Compresses contact records into tactile memories that a coding agent can retrieve when generating new programs. | — |
| 2026-11-30 | [CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation](https://arxiv.org/abs/2611.40563) | Monitors execution and preserves reusable experience for subsequent attempts. | — |
| 2026-11-26 | [LEAP: Lean as Policy for Verifiable Robot Control](https://arxiv.org/abs/2611.36564) | Uses constraints written in Lean to find and verify actions before executing them in simulation. | — |
| 2026-11-26 | [Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation](https://arxiv.org/abs/2611.35981) | Switches between a learned policy and generated code within a task stage while preserving context across handoffs. | — |
| 2026-11-22 | [Contact Harness: Enabling VLM Agents to Perform Contact-Rich Manipulation](https://arxiv.org/abs/2611.29377) | Combines vision, force, and tactile feedback to evaluate adaptation during contact-rich manipulation. | — |
| 2026-11-20 | [Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance](https://arxiv.org/abs/2611.27182) | Lets an agent write execution monitors that interrupt a running policy and trigger replanning when the scene changes. | [Project](https://umass-embodied-agi.github.io/TripwireAgent/) |
| 2026-11-12 | [ACE-CaP-0: Real-World Code-as-Policies in the Era of Experience](https://arxiv.org/abs/2611.16872) | Requests demonstrations or runs simulations as needed, then saves skills learned through physical interaction as executable programs. | — |
| 2026-11-01 | [Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560) | Gives different open-weight models a shared tool interface and execution feedback. | [Code](https://github.com/Open-RUA/uni-robot-agent) |
| 2026-10-13 | [EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence](https://arxiv.org/abs/2610.18867) | Saves programs and lessons across episodes for reuse with a frozen base model. | [Project](https://lab.einsia.ai/embodiedevo/) · [Code](https://github.com/Einsia/EmbodiedEvo) |
| 2026-10-01 | [OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies](https://arxiv.org/abs/2610.02459) | Gives an off-the-shelf coding agent a native ROS 2 workspace and tests zero-shot manipulation in simulation. | [Code](https://github.com/terminalworld/OpenRUA) · [Reading notes](docs/classics.md#openrua) |
| 2026-09-29 | [RoboHarness: Minimal Coding Harness, General Robot Agents](https://arxiv.org/abs/2610.14018) | Provides a minimal coding interface across robot embodiments and studies how interaction trajectories from different toolsets can support joint training. | [Project](https://roboharness-lab.github.io/) · [Code](https://github.com/BinceQu/RoboHarness) |
| 2026-09-24 | [Robo-Harness K1: Harnessing Robot-Use Agents via Perception Augmentation](https://arxiv.org/abs/2609.29389) | Exposes region grounding, depth measurements, and grasp candidates as tools and explores distillation from a stronger model's trajectories. | — |
| 2026-09-11 | [Agent as Policy for Robotic Manipulation](https://arxiv.org/abs/2609.12541) | Uses physical feedback to revise control code and studies how reusing prior experience affects repeated tasks. | [Code](https://github.com/agent-as-policy-2026/agent-as-policy) · [Reading notes](docs/classics.md#agent-as-policy) |
| 2026-09-09 | [Show-Harness: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522) | Connects vision-language models to different robots through discrete semantic actions and evaluates zero-shot and fine-tuned models. | — |
| 2026-06-30 | [ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) | Uses execution traces to revise robot programs, search for alternative solutions, and retain validated fixes in a reusable library. | [Project](https://research.nvidia.com/labs/gear/aspire/) · [Code](https://github.com/NVlabs/ASPIRE) · [Reading notes](docs/classics.md#aspire) |
| 2026-06-17 | [Playful Agentic Robot Learning](https://arxiv.org/abs/2606.19419) | Uses self-directed play to acquire skills and evaluates reuse on held-out manipulation tasks with a frozen library. | [Project](https://playful-rats.github.io/) · [Code](https://github.com/Playful-RATs/rats) |

#### Post-training and distillation

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-03 | [Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021) | Reduces inference latency with concise expert trajectories, 3D perception tools, and reinforcement learning in simulation. | [Project](https://roboterax.github.io/Fast-RUA/) · [Code](https://github.com/roboterax/Fast-RUA) |
| 2026-12-02 | [On-Policy Distillation for Compact VLM Planners in Physical Harnesses](https://arxiv.org/abs/2612.03077) | Distills from interactions collected by the student model so training covers states reached through its own errors. | — |
| 2026-12-01 | [InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning](https://arxiv.org/abs/2612.04415) | Uses reinforcement learning to train a high-level planner to track the state that results from low-level actions. | — |
| 2026-11-19 | [EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL](https://arxiv.org/abs/2611.26196) | Distills teacher tool calls and combines supervised fine-tuning with outcome rewards to train a closed-loop agent. | — |
| 2026-11-13 | [Training Reasoning Models in Simulation to Natively Use Real Robots](https://arxiv.org/abs/2611.18562) | PEAR trains an open-weight model to output end-effector poses using reinforcement learning in simulation, then evaluates transfer to a physical robot. | [Code](https://github.com/mit-han-lab/pear) · [Reading notes](docs/classics.md#pear) |
| 2026-10-29 | [CaPtain: Post-Training Open Robot-Use Agents with a Physics Critic](https://arxiv.org/abs/2610.40799) | Uses a physics critic with access to simulator state to assign credit across tool calls. The critic is removed at test time. | [Project](https://waltstephen.github.io/captain/) |
| 2026-06-18 | [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980) | Combines automatic resets, outcome verification, and physical rollouts so a coding agent can revise policy training and evaluation across iterations. | [Project](https://research.nvidia.com/labs/gear/enpire/) · [Code](https://github.com/NVlabs/ENPIRE) |
| 2026-06-16 | [Guava: Distilling Frontier VLMs into a Compact Agent through a Robotic Manipulation Harness](https://arxiv.org/abs/2606.18363) | Distills trajectories from a stronger model through a shared manipulation interface and uses reinforcement learning to improve the smaller model's tool use. | [Code](https://github.com/hdacnw/guava-release) |

#### Benchmarks and system comparisons

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-07 | [e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501) | Pairs visual capability probes with bimanual execution in the same episode to locate gaps between understanding and action. | [Project](https://bbbbhua1.github.io/e2RUA-page/) · [Code](https://github.com/roboquiz/roboquiz) |
| 2026-12-07 | [RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks](https://arxiv.org/abs/2612.10561) | Uses a shared mid-level action interface to test active perception, memory, physical reasoning, verification, and recovery in simulation. | — |
| 2026-11-25 | [Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778) | Compares agent orchestration, code structure, and model call timing across eight simulation benchmarks. | [Code](https://github.com/google-research/x-as-policies) |
| 2026-11-23 | [Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness](https://arxiv.org/abs/2611.31201) | Uses controlled comparisons to study prompting, action spaces, and tool use when frontier models act as robot policies. | [Project](https://dravenalg.github.io/projects/Embo-Harness/) |
| 2026-11-11 | [JustRUA: A Controlled Study of GPT-6 Robot-Use Agents](https://arxiv.org/abs/2611.16009) | Starts from the official RoboDojo interface and isolates the effects of observation history, action duration, and scene geometry. | [Project](https://zefanw.github.io/JustRUA/) |
| 2026-10-20 | [Large Multimodal Models for Direct Robot Control: GPT-6 as a Beginning](https://arxiv.org/abs/2610.28259) | Probes depth, tactile feedback, and in-context learning for direct manipulation and introduces LIBERO-GeoMotion for geometry-constrained tasks. | [Project](https://6uooon9.github.io/GPT-GEAR/) · [Code](https://github.com/6UOOON9/GPT-GEAR) |
| 2026-09-29 | [Systematically Exploring the Capabilities of GPT-6 Astra as Embodied Policies](https://arxiv.org/abs/2609.38537) | Compares direct control, coordination with learned policies, and feedback-driven adaptation across six task domains. | [Project](https://galaxygeneralrobotics.github.io/astra-policy/) |
| 2026-09-27 | [CodeActionBench: Evaluating Agentic Code-as-Policy for Embodied Manipulation](https://arxiv.org/abs/2609.33807) | Uses 25 manipulation tasks to assess how multimodal models turn visual reasoning into executable code. | — |
| 2026-09-23 | [What Stops Recursive Self-Improvement in Robotics? Lessons from 123 Rounds of Agentic Skill Discovery](https://arxiv.org/abs/2609.31760) | Examines why local skill fixes passed their tests while a long-horizon manipulation task remained unsolved after repeated improvement rounds. | [Reading notes](docs/classics.md#when-skill-improvements-stop-compounding) |
| 2026-09-21 | [An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond](https://arxiv.org/abs/2609.24170) | Compares three language models as direct controllers across all 42 RoboDojo simulation tasks. | [Author report](https://roboprobe.org/blog/gpt-6-astra-eval/) · [Reading notes](docs/classics.md#an-unexpected-robot-policy) |
| 2026-07-05 | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) | Offers a common benchmark for simulated and physical manipulation, including tests of precision, memory, and long-horizon execution. | [Project](https://robodojo-benchmark.com/) · [Code](https://github.com/RoboDojo-Benchmark/RoboDojo) |
| 2026-04-10 | [RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860) | Uses controlled scene changes to probe visual, procedural, and relational capabilities in task-generalist policies. | [Project](https://research.nvidia.com/labs/srl/projects/robolab/) |
| 2026-03-23 | [CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](https://arxiv.org/abs/2603.22435) | CaP-Gym provides an interactive environment, and CaP-Bench compares action abstractions and feedback settings. | [ICML 2026](https://proceedings.mlr.press/v306/fu26u.html) · [Code](https://github.com/capgym/cap-x) · [Reading notes](docs/classics.md#cap-x) |
| 2026-03-04 | [RoboCasa365: A Large-Scale Simulation Framework for Training and Benchmarking Generalist Robots](https://arxiv.org/abs/2603.04356) | Provides kitchen scenes, everyday tasks, and demonstrations for mobile manipulation training and evaluation. | [Project](https://robocasa.ai/) |
| 2026-02-11 | [MolmoSpaces: A Large-Scale Open Ecosystem for Robot Navigation and Manipulation](https://arxiv.org/abs/2602.11337) | Provides indoor scenes and object assets for large-scale simulation of navigation and manipulation. | [Project](https://molmospaces.allen.ai/) |

#### Surveys and tutorials

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-04 | [Recursive Self-Improvement in Embodied Agents: What the Robot Experiments Show](https://arxiv.org/abs/2612.06775) | Reviews how embodied systems improve policies, skill libraries, and later learning procedures across iterations. | — |
| 2026-12-03 | [Agentic Policies: A Tutorial](https://arxiv.org/abs/2612.06301) | Uses a Push-T example to show how to connect a language model to observations, tools, and a controller. | [Code](https://github.com/VT-Collab/agentic-tutorial) |
| 2026-10-14 | [Towards Agentic Robots: Model, Data, Environment, and Harness](https://arxiv.org/abs/2610.20442) | Surveys agentic robotics through its models, data, environments, and robot interaction interfaces. | — |

### 2025

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2025-10-04 | [LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization](https://arxiv.org/abs/2510.03827) | Tests robustness to distribution shifts in LIBERO by changing objects, initial states, instructions, and environments. | [Code](https://github.com/Zxy-MLlab/LIBERO-PRO) |
| 2025-02-08 | [HAMSTER: Hierarchical Action Models For Open-World Robot Manipulation](https://arxiv.org/abs/2502.05485) | Passes a 2D path from a high-level vision-language model to a low-level 3D control policy. | [ICLR 2025](https://openreview.net/forum?id=h7aQxzKbq6) · [Project](https://hamster-robot.github.io/) |
| 2025-01-08 | [Robotic Programmer: Video Instructed Policy Code Generation for Robotic Manipulation](https://arxiv.org/abs/2501.04268) | Synthesizes policy-code training data from videos collected in the wild and uses the generated programs for manipulation. | — |

### 2024

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2024-09-03 | [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652) | Generates spatiotemporal keypoint constraints for an optimizer that computes arm motions. | [Project](https://rekep-robot.github.io/) · [Code](https://github.com/huangwl18/ReKep) |
| 2024-02-25 | [RoboCodeX: Multimodal Code Generation for Robotic Behavior Synthesis](https://arxiv.org/abs/2402.16117) | Trains a model to generate robot programs that combine visual grounding and control APIs. | [ICML 2024](https://proceedings.mlr.press/v235/mu24a.html) |
| 2024-02-22 | [RoboScript: Code Generation for Free-Form Manipulation Tasks across Real and Simulation](https://arxiv.org/abs/2402.14623) | Uses a shared ROS interface to test whether generated programs run in simulation and on different robot arms. | — |
| 2024-01-22 | [OK-Robot: What Really Matters in Integrating Open-Knowledge Models for Robotics](https://arxiv.org/abs/2401.12202) | Assembles existing perception, navigation, and grasping modules for open-vocabulary mobile pick-and-drop in real homes. | [RSS 2024](https://www.roboticsproceedings.org/rss20/p091.html) · [Project](https://ok-robot.github.io/) · [Code](https://github.com/ok-robot/ok-robot) |

### 2023

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2023-07-12 | [SayPlan: Grounding Large Language Models using 3D Scene Graphs for Scalable Robot Task Planning](https://arxiv.org/abs/2307.06135) | Searches task-relevant parts of a 3D scene graph and uses simulator feedback to revise long-horizon plans. | [CoRL 2023](https://proceedings.mlr.press/v229/rana23a.html) · [Project](https://sayplan.github.io/) |
| 2023-07-12 | [VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://arxiv.org/abs/2307.05973) | Composes 3D value maps that encode goals and obstacle constraints, then optimizes trajectories against them. | [Project](https://voxposer.github.io/) · [Reading notes](docs/classics.md#voxposer) |
| 2023-06-05 | [LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) | Uses simulated manipulation tasks to measure knowledge transfer in lifelong robot learning. | [Code](https://github.com/Lifelong-Robot-Learning/LIBERO) |

### 2022

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2022-09-22 | [ProgPrompt: Generating Situated Robot Task Plans using Large Language Models](https://arxiv.org/abs/2209.11302) | Uses program-like prompts to describe available objects and actions and generate executable task plans. | [Project](https://progprompt.github.io/) · [Code](https://github.com/NVlabs/progprompt-vh) |
| 2022-09-16 | [Code as Policies: Language Model Programs for Embodied Control](https://arxiv.org/abs/2209.07753) | Turns natural language instructions into executable programs that call perception and control APIs. | [ICRA 2023](https://doi.org/10.1109/ICRA48891.2023.10160591) · [Project](https://code-as-policies.github.io/) · [Reading notes](docs/classics.md#code-as-policies) |
| 2022-07-12 | [Inner Monologue: Embodied Reasoning through Planning with Language Models](https://arxiv.org/abs/2207.05608) | Feeds scene descriptions, success signals, and human input back into online planning. | [CoRL 2022](https://proceedings.mlr.press/v205/huang23c.html) · [Reading notes](docs/classics.md#inner-monologue) |
| 2022-04-04 | [Do As I Can, Not As I Say: Grounding Language in Robotic Affordances](https://arxiv.org/abs/2204.01691) | Combines a language model's estimate of skill relevance with a learned estimate of whether the skill can succeed. | [CoRL 2022](https://proceedings.mlr.press/v205/ichter23a.html) · [Reading notes](docs/classics.md#saycan) |
| 2022-01-18 | [Language Models as Zero-Shot Planners: Extracting Actionable Knowledge for Embodied Agents](https://arxiv.org/abs/2201.07207) | Uses a language model to propose plans and maps them to actions that a virtual agent can execute. | — |

<!-- END PAPER INDEX -->

## Contributing and license

Contributions are welcome, including papers, code links, reproductions on physical robots, and evidence of follow-up use. See the [contributing guide](CONTRIBUTING.md).

The original notes and listings use [CC0 1.0](LICENSE). External papers, code, and images retain their own licenses.
