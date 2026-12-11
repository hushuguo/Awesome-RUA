# Awesome RUA [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

![A robot arm lifts a cube beside a monitor showing a task, missed-grasp feedback, and a retry with an adjusted offset.](assets/rua-workbench-agent.jpg)

**A robot-use agent (RUA)** uses a language or vision-language model to turn instructions into robot actions. It calls tools or writes code, observes the result, and decides what to do next.

“Put the cube in the tray.” The first grasp misses. The agent checks the camera image, shifts the gripper, and tries again.

**[Search and filter papers ↗](https://hushuguo.github.io/Awesome-RUA/)** · [What is RUA](#what-is-a-robot-use-agent) · [Technical paths](#technical-paths) · [Recent key papers](#recent-key-papers) · [All papers](#all-papers) · [Start here](#start-here) · [Workbench](docs/workbench.md) · [Benchmarks](docs/resources.md) · [Evidence](docs/evidence.md) · [Contribute](#contributing-and-license)

## Papers

### What is a robot-use agent

The name **robot-use agent (RUA)** follows MIT researcher **Phillip Isola's** essay [*Robot-Use Agents*](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html) (September 7, 2026). Isola framed the robot as a tool a general-purpose AI can operate, much as a computer-use agent operates a computer. The approach predates the name: Isola points to work including [SayCan](https://arxiv.org/abs/2204.01691) and [Code as Policies](https://arxiv.org/abs/2209.07753), both first posted in 2022. [OpenRUA](https://arxiv.org/abs/2610.02459) later demonstrated the idea with coding agents using native ROS 2.

**Working definition for this list:** a language or vision-language agent uses a robot interface to choose, execute, or revise actions in response to observations. The interface may expose motion targets, executable code, or learned skills. Feedback can return to the model, be handled inside generated code, or both. For a minimal example, see the [Push-T tutorial](https://agenticpolicies.org/tutorial/).

#### Scope

We include robot-use systems, their interfaces, and papers that directly explain or evaluate the sense–decide–act loop. We also list a few precursors and training methods that inform that loop. For broader coverage, see [Awesome Embodied Benchmarks](https://github.com/MXITeam/awesome-embodied-benchmarks) and [Awesome VLA / VA / VLN](https://github.com/jonyzhang2023/awesome-embodied-vla-va-vln).

### RUA versus related concepts

| Concept | What it describes | Boundary with RUA |
| --- | --- | --- |
| Embodied AI | The broad field of agents that perceive and act in an environment. | RUA is one approach within it; an embodied policy need not use a language-model agent or a programmable interface. |
| [Vision-language-action model (VLA)](https://arxiv.org/abs/2307.15818) | A model trained to map observations and language to robot actions or action chunks. | A standalone VLA is a policy. A RUA may call it as a skill, check the result, and decide whether to continue, retry, or switch. |
| [World model](https://arxiv.org/abs/1803.10122) and [world-action model (WAM)](https://arxiv.org/abs/2610.07922) | A world model predicts what may happen. A WAM couples future prediction with robot action generation or selection. | Either can be a component: the agent can consult a predictor before acting or delegate execution to a WAM. The RUA label describes how the overall system operates the robot. |
| [Code as Policies](https://arxiv.org/abs/2209.07753) | Uses model-generated programs as robot policies. | Code is one RUA interface. Other agents choose motion targets or call skills. A generated program can run on its own afterward, without a model in the execution loop. |

### Technical paths

The first design choice is **who decides the next motion at execution time**. The second is **what the system learns or caches to make later execution faster or better**.

| Path | Division of work | Examples |
| --- | --- | --- |
| Direct motion via tools | The model chooses motion targets or semantic action units; a fixed interpreter or conventional controller executes them. This can bypass a learned System 1 policy, but still relies on low-level robot control. | [Show-Harness](https://arxiv.org/abs/2609.10522), [Robo-Harness K1](https://arxiv.org/abs/2609.29389) |
| Code as the control interface | The agent writes and runs programs that call sensing and motion APIs or native middleware. The program can close a fast feedback loop without asking the model at every control tick. | [OpenRUA](https://arxiv.org/abs/2610.02459), [AMP1](https://arxiv.org/abs/2611.09892) |
| Hierarchical skill orchestration | The agent chooses a subgoal, calls a VLA, WAM, or controller through a harness, then uses feedback to decide what to do next. The skill handles high-rate execution. | [X-Harness](https://arxiv.org/abs/2611.34778), [InSync](https://arxiv.org/abs/2612.04415) |

Two ways to extend any of these paths:

- **Reduce model calls or latency.** [Fast-RUA](https://arxiv.org/abs/2612.06021) trains a smaller agent to reason concisely and use 3D perception tools. [FlashRUA](https://arxiv.org/abs/2612.13580) queues short actions that a monitor can interrupt.
- **Reuse experience.** [Robota-RSI](https://arxiv.org/abs/2612.13193) revises harness code and packages reusable skills while keeping model weights fixed. [CodeScaff](https://arxiv.org/abs/2612.16912) uses agent-written programs during training and deploys a learned visuomotor policy rather than the coding agent.

### Recent key papers

Editor's picks as of December 12, 2026. Each paper addresses a distinct design question; this is a reading list, not a leaderboard. The papers use different tasks, robots, and evaluation budgets.

| First submission | Paper | Why read it |
| --- | --- | --- |
| 2026-12-10 | [CodeScaff](https://arxiv.org/abs/2612.16912) | **Agent to policy:** how to turn brittle generated programs into reactive visuomotor policies. |
| 2026-12-08 | [FlashRUA](https://arxiv.org/abs/2612.13580) | **Interruptible execution:** how to run an action queue without waiting for replanning at every step. |
| 2026-12-08 | [Robota-RSI](https://arxiv.org/abs/2612.13193) | **Harness reuse:** how to improve and transfer tools without changing foundation-model weights. |
| 2026-12-03 | [Fast-RUA](https://arxiv.org/abs/2612.06021) | **Latency:** what dedicated 3D tools and shorter reasoning traces change for an open-weight agent. |
| 2026-12-01 | [InSync](https://arxiv.org/abs/2612.04415) | **Execution feedback:** how to train the planner to react to what a skill actually did. |
| 2026-11-25 | [X-Harness](https://arxiv.org/abs/2611.34778) | **Harness design:** controlled simulation studies on when the agent should call a learned policy, use a tool, or intervene. |
| 2026-11-06 | [AMP1](https://arxiv.org/abs/2611.09892) | **Direct control:** what a generalist model can do by writing and running code, without a library of manipulation skills. |

### All papers

<!-- BEGIN PAPER INDEX -->

[2026](#2026) · [2025](#2025) · [2024](#2024) · [2023](#2023) · [2022](#2022)

Dates refer to the first arXiv submission. Each entry links to the authors' code, project page, or published version when available. We [review weekly arXiv suggestions](CONTRIBUTING.md#review-weekly-arxiv-candidates) before adding them to the list.

### 2026

[Inference and execution feedback](#inference-and-execution-feedback) · [Post-training and distillation](#post-training-and-distillation) · [Benchmarks and system comparisons](#benchmarks-and-system-comparisons) · [Surveys and tutorials](#surveys-and-tutorials)

#### Inference and execution feedback

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-08 | [FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues, Quick Preemption, and Queue-Level RL](https://arxiv.org/abs/2612.13580) | Queues short actions that a visual monitor can interrupt, then trains a compact planner to complete tasks with fewer calls and steps. | — |
| 2026-12-08 | [Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448) | Connects coding agents to robots through ROS 2 and turns interaction experience into reusable skills or standalone control programs. | [Project](https://kinex-agent.org/) · [Code](https://github.com/stacx-lab/kinex) |
| 2026-12-08 | [GraphGit: A Robotic Manipulation System with Scene-Graph Memory and Checkable World Modeling](https://arxiv.org/abs/2612.13192) | Records scene changes as typed graph commits, proposes the next subgoal for a VLA, and checks it against observed changes. | — |
| 2026-12-07 | [ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | Converts tactile images into compact physical states that a vision-language model or generated policy can use during manipulation. | [Project](https://jaewony-agilab.github.io/ToaSt/) |
| 2026-12-04 | [SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860) | Lets a vision-language model specify motion objectives and constraints, then revise them when local adjustments no longer improve execution. | — |
| 2026-12-04 | [Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work](https://arxiv.org/abs/2612.06958) | Connects a coding agent to robot capabilities through a bidirectional protocol, combining policy guidance and physical feedback with resumable task state. | — |
| 2026-12-03 | [Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents](https://arxiv.org/abs/2612.05002) | Uses explicit geometric instructions and action verification to narrow the choices available to open-weight robot agents. | [Code](https://github.com/Harbara-Ai/ManipISA) |
| 2026-12-02 | [Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation](https://arxiv.org/abs/2612.04330) | StageCraft reconstructs a task-relevant 3D scene and rehearses candidate motions in a resettable environment. | [Code](https://github.com/yy-yi/StageCraft) |
| 2026-12-02 | [ANCHOR: An Executive Runtime Harness for Zero-Shot Vision-Language Navigation and Mobile Manipulation](https://arxiv.org/abs/2612.02981) | Runs VLM decisions through typed robot actions, maintains execution state outside the model, and checks visual grounding before motion and outcomes afterward. | — |
| 2026-12-01 | [TouchMem: Improving Embodied Coding Agents with Tactile Memory](https://arxiv.org/abs/2612.01109) | Compresses contact records into tactile memories that a coding agent can retrieve when generating new programs. | [Project](https://flyingc2004.github.io/TouchMem/) · [Code](https://github.com/FVL-Repo/TouchMem) |
| 2026-11-30 | [RoboVerify: A Self-Verification Framework for Agentic Robotics](https://arxiv.org/abs/2611.40769) | Uses geometric evidence to verify candidate actions when a tool-using agent takes over after a learned manipulation policy fails. | [Project](https://roboverify.github.io/) · [Code](https://github.com/yzliu84/RoboVerify) · [Reading notes](docs/classics.md#roboverify) |
| 2026-11-30 | [CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation](https://arxiv.org/abs/2611.40563) | Monitors execution and preserves reusable experience for subsequent attempts. | [Project](https://hollow2003.github.io/CaAP-ProjectPage/) |
| 2026-11-28 | [Code as Tactile Supervisor: Grounding Robot Agents with Demonstration Priors and Tactile Supervision](https://arxiv.org/abs/2611.38632) | Compiles a manipulation plan from a human demonstration into a local program that uses tactile feedback to monitor contact and adjust motion. | [Project](https://iairplane.github.io/tactile_agent_page/) |
| 2026-11-27 | [Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents](https://arxiv.org/abs/2611.36808) | Has a coding agent build an executable task model that predicts subgoal outcomes and helps detect failures and recover during execution. | — |
| 2026-11-26 | [LEAP: Lean as Policy for Verifiable Robot Control](https://arxiv.org/abs/2611.36564) | Uses constraints written in Lean to find and verify actions before executing them in simulation. | [Project](https://lean-as-policy.github.io/) |
| 2026-11-26 | [Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation](https://arxiv.org/abs/2611.35981) | Switches between a learned policy and generated code within a task stage while preserving context across handoffs. | — |
| 2026-11-22 | [Contact Harness: Enabling VLM Agents to Perform Contact-Rich Manipulation](https://arxiv.org/abs/2611.29377) | Combines vision, force, and tactile feedback to evaluate adaptation during contact-rich manipulation. | [Project](https://ntumars.github.io/ContactHarness/) · [Code](https://github.com/NTUMARS/Contact-Harness) |
| 2026-11-20 | [Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance](https://arxiv.org/abs/2611.27182) | Lets an agent write execution monitors that interrupt a running policy and trigger replanning when the scene changes. | [Project](https://umass-embodied-agi.github.io/TripwireAgent/) |
| 2026-11-12 | [ACE-CaP-0: Real-World Code-as-Policies in the Era of Experience](https://arxiv.org/abs/2611.16872) | Requests demonstrations or runs simulations as needed, then saves skills learned through physical interaction as executable programs. | [Project](https://acerobotics2025.github.io/ACE-CaP/) |
| 2026-11-06 | [On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892) | Lets a generalist model write and run Python for sensing and direct manipulation, then checks how a persistent memory affects later episodes. | [Code](https://github.com/apple-aiml-research/ml-amp) · [Project](https://apple-aiml-research.github.io/ml-amp/) |
| 2026-11-01 | [Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560) | Gives different open-weight models a shared tool interface and execution feedback. | [Code](https://github.com/Open-RUA/uni-robot-agent) |
| 2026-10-30 | [RoboArchitect: Automating the Design of Robotic Agents with Persistent Memory](https://arxiv.org/abs/2610.42141) | Uses rollout feedback to revise the controller code and persistent memory around a frozen robot policy. | [Code](https://github.com/roboarchitect-ai/RoboArchitect) · [Project](https://roboarchitect-ai.github.io/) |
| 2026-10-13 | [EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence](https://arxiv.org/abs/2610.18867) | Saves programs and lessons across episodes for reuse with a frozen base model. | [Project](https://lab.einsia.ai/embodiedevo/) · [Code](https://github.com/Einsia/EmbodiedEvo) |
| 2026-10-01 | [OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies](https://arxiv.org/abs/2610.02459) | Gives an off-the-shelf coding agent a native ROS 2 workspace and tests zero-shot manipulation in simulation. | [Code](https://github.com/terminalworld/OpenRUA) · [Reading notes](docs/classics.md#openrua) |
| 2026-09-29 | [RoboHarness: Minimal Coding Harness, General Robot Agents](https://arxiv.org/abs/2610.14018) | Provides a minimal coding interface across robot embodiments and studies how interaction trajectories from different toolsets can support joint training. | [Project](https://roboharness-lab.github.io/) · [Code](https://github.com/BinceQu/RoboHarness) |
| 2026-09-24 | [Robo-Harness K1: Harnessing Robot-Use Agents via Perception Augmentation](https://arxiv.org/abs/2609.29389) | Exposes region grounding, depth measurements, and grasp candidates as tools and explores distillation from a stronger model's trajectories. | [Project](https://robo-harness.github.io/k1/) · [Code](https://github.com/Robo-Harness/k1) |
| 2026-09-11 | [Agent as Policy for Robotic Manipulation](https://arxiv.org/abs/2609.12541) | Uses physical feedback to revise control code and studies how reusing prior experience affects repeated tasks. | [Code](https://github.com/agent-as-policy-2026/agent-as-policy) · [Reading notes](docs/classics.md#agent-as-policy) |
| 2026-09-09 | [Show-Harness: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522) | Connects vision-language models to different robots through discrete semantic actions and evaluates zero-shot and fine-tuned models. | [Project](https://showlab.github.io/Show-Harness) · [Code](https://github.com/showlab/Show-Harness) |
| 2026-06-30 | [ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) | Uses execution traces to revise robot programs, search for alternative solutions, and retain validated fixes in a reusable library. | [Project](https://research.nvidia.com/labs/gear/aspire/) · [Code](https://github.com/NVlabs/ASPIRE) · [Reading notes](docs/classics.md#aspire) |
| 2026-06-17 | [Playful Agentic Robot Learning](https://arxiv.org/abs/2606.19419) | Uses self-directed play to acquire skills and evaluates reuse on held-out manipulation tasks with a frozen library. | [Project](https://playful-rats.github.io/) · [Code](https://github.com/Playful-RATs/rats) |

#### Post-training and distillation

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-10 | [CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies](https://arxiv.org/abs/2612.16912) | Uses agent-written programs to start reinforcement learning, then distills teacher demonstrations and corrections into visuomotor policies for mobile bimanual manipulation. | [Code](https://github.com/123qwedsa123/CodeScaff) · [Project](https://123qwedsa123.github.io/CodeScaff/) |
| 2026-12-08 | [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) | Uses execution feedback to refine a coding agent's instructions and tools with fixed model weights, then packages them as reusable skills. | [Project](https://robota-ai.github.io/robota-rsi/) |
| 2026-12-03 | [Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021) | Reduces inference latency with concise expert trajectories, 3D perception tools, and reinforcement learning in simulation. | [Project](https://roboterax.github.io/Fast-RUA/) · [Code](https://github.com/roboterax/Fast-RUA) |
| 2026-12-02 | [On-Policy Distillation for Compact VLM Planners in Physical Harnesses](https://arxiv.org/abs/2612.03077) | Distills from interactions collected by the student model so training covers states reached through its own errors. | [Core code](https://github.com/LilRodriguez/opd4phyAgent) |
| 2026-12-01 | [Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://arxiv.org/abs/2612.02557) | Trains open-weight agents to predict end-effector actions using simulation reinforcement learning and distillation, then evaluates transfer to physical robots. | [Project](https://molinx.com/research/neso/) · [Code](https://github.com/molinx-ai/Neso) |
| 2026-12-01 | [InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning](https://arxiv.org/abs/2612.04415) | Uses reinforcement learning to train a high-level planner to track the state that results from low-level actions. | [Project](https://insync-robotics.github.io/) · [Code](https://github.com/InSync-robotics/InSync) |
| 2026-11-30 | [Harness²: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation](https://arxiv.org/abs/2611.41846) | Uses a coding agent to train stage-specific visuomotor skills and visual localizers in simulation for a VLM to invoke during precise manipulation. | [Code](https://github.com/GalaxyGeneralRobotics/Harness-2) · [Project](https://galaxygeneralrobotics.github.io/Harness-2/) |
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
| 2026-12-04 | [Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics](https://arxiv.org/abs/2612.06920) | Uses simulated bicycle riding to isolate the effect of control deadlines and compare direct model control, generated controllers, and a PPO policy. | [Project](https://by-crux.github.io/thinking-faster/) · [Code](https://github.com/By-Crux/thinking-faster) |
| 2026-12-02 | [What Does the Success Rate Hide? Auditing Open-Weight Code-as-Policy Benchmarks for Deployment](https://arxiv.org/abs/2612.02930) | Tests 21 open-weight models and shows how privileged observations, silent failures, and evaluation bugs complicate the interpretation of code-as-policy success rates. | [Project](https://forall-labs.github.io/OpenCaP/) · [Code](https://github.com/forall-labs/OpenCaP) |
| 2026-12-01 | [RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents](https://arxiv.org/abs/2612.02012) | Generates simulated escape rooms and validates their solutions through symbolic planning and physical simulation to assess long-horizon robot use. | [Project](https://fudancvl.github.io/robotics/roboescape/) · [Code](https://github.com/FudanCVL/RoboEscape) |
| 2026-11-27 | [RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies](https://arxiv.org/abs/2611.37041) | Tests multi-turn manipulation tasks where later actions depend on observations, outcomes, or user preferences learned in earlier turns. | — |
| 2026-11-25 | [Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778) | Compares agent orchestration, code structure, and model call timing across eight simulation benchmarks. | [Code](https://github.com/google-research/x-as-policies) |
| 2026-11-23 | [Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness](https://arxiv.org/abs/2611.31201) | Uses controlled comparisons to study prompting, action spaces, and tool use when frontier models act as robot policies. | [Project](https://dravenalg.github.io/projects/Embo-Harness/) |
| 2026-11-11 | [JustRUA: A Controlled Study of GPT-6 Robot-Use Agents](https://arxiv.org/abs/2611.16009) | Starts from the official RoboDojo interface and isolates the effects of observation history, action duration, and scene geometry. | [Project](https://zefanw.github.io/JustRUA/) |
| 2026-10-20 | [Large Multimodal Models for Direct Robot Control: GPT-6 as a Beginning](https://arxiv.org/abs/2610.28259) | Probes depth, tactile feedback, and in-context learning for direct manipulation and introduces LIBERO-GeoMotion for geometry-constrained tasks. | [Project](https://6uooon9.github.io/GPT-GEAR/) · [Code](https://github.com/6UOOON9/GPT-GEAR) |
| 2026-09-29 | [Systematically Exploring the Capabilities of GPT-6 Astra as Embodied Policies](https://arxiv.org/abs/2609.38537) | Compares direct control, coordination with learned policies, and feedback-driven adaptation across six task domains. | [Project](https://galaxygeneralrobotics.github.io/astra-policy/) |
| 2026-09-27 | [CodeActionBench: Evaluating Agentic Code-as-Policy for Embodied Manipulation](https://arxiv.org/abs/2609.33807) | Uses 25 manipulation tasks to assess how multimodal models turn visual reasoning into executable code. The authors say the full dataset is not released. | [Project](https://codeactionbench.org/) · [Code](https://github.com/lyhkk/CodeActionBench) |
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
| 2026-10-14 | [Towards Agentic Robots: Model, Data, Environment, and Harness](https://arxiv.org/abs/2610.20442) | Surveys agentic robotics through its models, data, environments, and robot interaction interfaces. | [Survey resources](https://github.com/chonghanqin/Awesome-Agentic-Robots) |

### 2025

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2025-10-04 | [LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization](https://arxiv.org/abs/2510.03827) | Tests robustness to distribution shifts in LIBERO by changing objects, initial states, instructions, and environments. | [Code](https://github.com/Zxy-MLlab/LIBERO-PRO) |
| 2025-02-08 | [HAMSTER: Hierarchical Action Models For Open-World Robot Manipulation](https://arxiv.org/abs/2502.05485) | Passes a 2D path from a high-level vision-language model to a low-level 3D control policy. | [ICLR 2025](https://openreview.net/forum?id=h7aQxzKbq6) · [Project](https://hamster-robot.github.io/) |
| 2025-01-08 | [Robotic Programmer: Video Instructed Policy Code Generation for Robotic Manipulation](https://arxiv.org/abs/2501.04268) | Synthesizes policy-code training data from videos collected in the wild and uses the generated programs for manipulation. | [Project](https://video2code.github.io/RoboPro-website/) · [Author page](https://ustcwhy.github.io/publications/robopro/) |

### 2024

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2024-09-03 | [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652) | Generates spatiotemporal keypoint constraints for an optimizer that computes arm motions. | [Project](https://rekep-robot.github.io/) · [Code](https://github.com/huangwl18/ReKep) |
| 2024-02-25 | [RoboCodeX: Multimodal Code Generation for Robotic Behavior Synthesis](https://arxiv.org/abs/2402.16117) | Trains a model to generate robot programs that combine visual grounding and control APIs. | [ICML 2024](https://proceedings.mlr.press/v235/mu24a.html) |
| 2024-02-22 | [RoboScript: Code Generation for Free-Form Manipulation Tasks across Real and Simulation](https://arxiv.org/abs/2402.14623) | Uses a shared ROS interface to test whether generated programs run in simulation and on different robot arms. | [Code](https://github.com/SgtVincent/RoboScript) |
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
| 2022-01-18 | [Language Models as Zero-Shot Planners: Extracting Actionable Knowledge for Embodied Agents](https://arxiv.org/abs/2201.07207) | Uses a language model to propose plans and maps them to actions that a virtual agent can execute. | [Project](https://huangwl18.github.io/language-planner/) · [Code](https://github.com/huangwl18/language-planner) |

<!-- END PAPER INDEX -->

## Start here

| If you want to… | Start with |
| --- | --- |
| Understand what the model controls | Read [Code as Policies](docs/classics.md#code-as-policies), then compare its predefined APIs with the native ROS 2 workspace in [OpenRUA](docs/classics.md#openrua). |
| Build a small example | Follow [one Push-T episode](docs/workbench.md#watch-the-policy-make-a-decision), then inspect the tool calls and inputs in the [author's tutorial](https://agenticpolicies.org/tutorial/). |
| Check a reliability claim | Open the [evidence guide](docs/evidence.md) to separate simulations from hardware studies, then compare [silent failures](docs/workbench.md#inspect-a-failure) and recovery protocols. |

### Recent updates

- **2026-12-12** Added the RUA definition and its source, a comparison with related concepts, a technical map, and a recent reading shortlist.
- **2026-12-12** Added seven papers on robot action interfaces, execution memory, and learning skills from agent-written code.
- **2026-12-11** Added question-led reading routes and a source-backed evaluation setting filter in the Paper Explorer.
- **2026-12-11** Added links to the authors' resources for 15 papers and sorted 13 papers from the first arXiv scan [by research topic](#2026).

<details>
<summary>Earlier updates</summary>

- **2026-12-09** Added 11 papers on planning, skill reuse, and evaluation. [Evaluation guide](docs/evaluation.md)
- **2026-12-09** Opened a workbench with a traceable Push-T episode and published failure data. [Workbench](docs/workbench.md)
- **2026-12-09** Added a weekly arXiv review PR with human scope and resource checks. [Contribution guide](CONTRIBUTING.md#review-weekly-arxiv-candidates)
</details>

### RUA in action

| Watch | What to look for |
| --- | --- |
| [Push-T episodes](https://agenticpolicies.org/tutorial/#episodes) | A language model uses tools to move and rotate a block. |
| [Code as Policies](https://code-as-policies.github.io/) | Generated programs draw on a whiteboard and arrange blocks. |
| [K1 demos](https://robo-harness.github.io/k1/#demos) | Perception overlays and tool calls in a robot harness. |
| [Contact Harness demo](https://ntumars.github.io/ContactHarness/#demo) | USB insertion and whiteboard wiping with contact feedback. |
| [Thinking Faster](https://by-crux.github.io/thinking-faster/#results) | Compare the simulated cyclist with the clock paused, with three seconds per decision, and in real time. |

[Reading routes](docs/classics.md#reading-routes-across-years) · [Paper notes](docs/classics.md) · [Author blogs](docs/blogs.md) · [Project comparison](docs/resources.md#compare-implementations-by-interface) · [Evaluation guide](docs/evaluation.md) · [Community impact](docs/community.md)

## Contributing and license

Found a paper that explains a missing piece, or did a published run behave differently on your setup? A short note with the source or a trace helps the next reader.

[Suggest a paper](https://github.com/hushuguo/Awesome-RUA/issues/new?template=paper.yml) · [Share a reproduction](https://github.com/hushuguo/Awesome-RUA/issues/new?template=reproduction.yml) · [Contributing guide](CONTRIBUTING.md)

The original notes and listings use [CC0 1.0](LICENSE). External papers, code, and images retain their own licenses.
