# Awesome RUA [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

![A robot arm lifts a cube beside a monitor showing a task, missed-grasp feedback, and a retry with an adjusted offset.](assets/rua-workbench-agent.jpg)

**Robot-use agents (RUAs)** use tools, code, or skills to operate robots and react to feedback.

**[Search and filter papers ↗](https://hushuguo.github.io/Awesome-RUA/)** · [What is RUA](#what-is-a-robot-use-agent) · [Technical paths](#technical-paths) · [Recent key papers](#recent-key-papers) · [All papers](#all-papers) · [Start here](#start-here) · [Workbench](docs/workbench.md) · [Benchmarks](docs/resources.md) · [Evidence](docs/evidence.md) · [Contribute](#contributing-and-license)

## Papers

### What is a robot-use agent

<details>
<summary>View the robot-use loop</summary>

<img src="assets/rua-loop.svg" width="600" height="350" alt="A task goes to a language or vision-language agent. The agent chooses or revises actions through tools, code, or skills. The robot executes and returns sensor or task feedback.">

</details>

**Term:** [Phillip Isola, *Robot-Use Agents*](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html) (September 7, 2026). **Earlier work:** [SayCan](https://arxiv.org/abs/2204.01691) and [Code as Policies](https://arxiv.org/abs/2209.07753) (2022).

<details>
<summary>Scope</summary>

We list agents that use a robot interface to choose, execute, or revise actions, plus closely related interfaces, training methods, and benchmarks. See [Awesome Embodied Benchmarks](https://github.com/MXITeam/awesome-embodied-benchmarks) and [Awesome VLA / VA / VLN](https://github.com/jonyzhang2023/awesome-embodied-vla-va-vln) for the broader field.

</details>

### RUA versus related concepts

<details>
<summary>View how RUA, VLA, and world models relate</summary>

<img src="assets/rua-concepts.svg" width="600" height="278" alt="A RUA is an approach within embodied AI. It may call a VLA or WAM for actions, query a world model for predictions, or run generated policy code.">

</details>

Sources: [RT-2 (VLA)](https://arxiv.org/abs/2307.15818) · [World Models](https://arxiv.org/abs/1803.10122) · [OpenWAM](https://arxiv.org/abs/2610.07922). A WAM couples prediction to action; a standalone VLA or WAM need not include an agent.

### Technical paths

<details>
<summary>View the three technical paths</summary>

<img src="assets/rua-technical-paths.svg" width="600" height="348" alt="In direct motion the agent picks motion targets and a controller executes them. With generated code a program reads sensors and commands the robot. In hierarchical control a harness calls a VLA or WAM skill for the agent's subgoal.">

</details>

1. **Direct motion:** [Show-Harness](https://arxiv.org/abs/2609.10522) · [Robo-Harness K1](https://arxiv.org/abs/2609.29389)
2. **Generated code:** [OpenRUA](https://arxiv.org/abs/2610.02459) · [AMP1](https://arxiv.org/abs/2611.09892)
3. **Skill orchestration:** [X-Harness](https://arxiv.org/abs/2611.34778) · [InSync](https://arxiv.org/abs/2612.04415)

**Across all three:** faster execution ([Fast-RUA](https://arxiv.org/abs/2612.06021), [FlashRUA](https://arxiv.org/abs/2612.13580)) · experience reuse ([Robota-RSI](https://arxiv.org/abs/2612.13193), [CodeScaff](https://arxiv.org/abs/2612.16912)).

### Recent key papers

Editor's picks · December 12, 2026 · Not a ranking

| Paper | Read it for |
| --- | --- |
| [CodeScaff](https://arxiv.org/abs/2612.16912) | Generated code → learned visuomotor policy |
| [FlashRUA](https://arxiv.org/abs/2612.13580) | Interruptible action queues |
| [Robota-RSI](https://arxiv.org/abs/2612.13193) | Reusable skills and harness improvement |
| [Fast-RUA](https://arxiv.org/abs/2612.06021) | Lower latency with 3D tools and shorter reasoning |
| [InSync](https://arxiv.org/abs/2612.04415) | Training the agent to react to skill outcomes |
| [X-Harness](https://arxiv.org/abs/2611.34778) | When to use a tool, call a policy, or intervene |
| [AMP1](https://arxiv.org/abs/2611.09892) | Direct manipulation with generated Python |

### All papers

<!-- BEGIN PAPER INDEX -->

[2026](#2026) · [2025](#2025) · [2024](#2024) · [2023](#2023) · [2022](#2022)

Dates refer to the first arXiv submission. Each entry links to the authors' code, project page, or published version when available. We [review weekly arXiv suggestions](CONTRIBUTING.md#review-weekly-arxiv-candidates) before adding them to the list.

### 2026

[Inference and execution feedback](#inference-and-execution-feedback) · [Post-training and distillation](#post-training-and-distillation) · [Benchmarks and system comparisons](#benchmarks-and-system-comparisons) · [Surveys and tutorials](#surveys-and-tutorials)

#### Inference and execution feedback

| First submission | Paper | Contribution | Resources |
| --- | --- | --- | --- |
| 2026-12-16 | [Act to See: Evolving Articulated Memory for Vision-Language Manipulation](https://arxiv.org/abs/2612.27082) | Uses a VLM to choose probing, manipulation, or stopping while updating articulated-object geometry, joint estimates, and task progress after each interaction. | [Project](https://lauyihong.github.io/act2see/) |
| 2026-12-16 | [Safety Handshakes: Bidirectional Assurances for Hierarchical Embodied Systems](https://arxiv.org/abs/2612.27056) | Passes semantic safety requirements down to robot controllers and sends invalidated assumptions back up to guide recovery in hierarchical manipulation. | — |
| 2026-12-16 | [StreamRUA: Full-Duplex Streaming Robot-Use Agents](https://arxiv.org/abs/2612.26902) | Streams robot commands during execution and checks each queued command against live object and robot state before committing or replanning. | [Code](https://github.com/synsis/StreamRUA) |
| 2026-12-16 | [Integrating Large Language Models with Decentralized Robotic Control for Complex Manipulation in Healthcare Environments](https://arxiv.org/abs/2612.26796) | Connects a retrieval-augmented GPT planner to separate ROS 2 perception and control nodes for multistep Kinova manipulation with visual and force feedback. | — |
| 2026-12-16 | [Can Astra Guide a VLA to Solve RoboMME? A Self-Evolving Harness for Memory-Dependent Manipulation](https://arxiv.org/abs/2612.26742) | Uses Astra to assign VLA subgoals, review budgets, and state monitors, then reuses prior episodes to revise supervision without changing VLA weights. | — |
| 2026-12-16 | [Explicit Intelligence: Scaling Real-Time and Closed-Loop Code-as-Policies for Robot Deployments](https://arxiv.org/abs/2612.26639) | Uses coding agents to refine nested robot statecharts in digital twins before deployment, where visual monitoring selects precompiled recovery branches. | — |
| 2026-12-16 | [MemFrontier: Unifying Memory and Exploration for Long-Term Robot Navigation](https://arxiv.org/abs/2612.26544) | Uses a VLM to choose between recalled observation keyframes and unexplored frontiers, then updates navigation memory after checking the target. | — |
| 2026-12-16 | [XR-Harness: Unified Embodiment Primitives for Physical Foundation Models](https://arxiv.org/abs/2612.26417) | Exposes shared embodiment primitives to VLMs and visuomotor policies through an asynchronous harness that records verified execution feedback. | [Code](https://github.com/X-Square-Robot/xr-harness) |
| 2026-12-16 | [LLM$^{2}$RBTP: Verified Multi-Robot Behavior Tree Planning and Runtime Adaptation](https://arxiv.org/abs/2612.26157) | Uses an LLM to generate synchronized behavior trees and validate budgeted replans from measured multi-robot failure states before deployment. | — |
| 2026-12-16 | [Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution](https://arxiv.org/abs/2612.26114) | Builds digital twins from robot video and uses simulation failures and real execution feedback to refine the rules of a robot coding agent. | [Project](https://jin-cao-tma.github.io/narcissus/) |
| 2026-12-16 | [RAMP: Risk-Aware Memory-Guided Planning for Embodied Agents](https://arxiv.org/abs/2612.25795) | Retrieves risk cases for LLM planner roles, combines their assessments to select a navigation skill, and independently checks it before execution. | — |
| 2026-12-15 | [SkillGEM: Agentic Skill Discovery through Action-Effect Mining - A Case Study on Real-World Robot Garment Manipulation](https://arxiv.org/abs/2612.25417) | Mines mismatches between a vision-language agent's intended and observed action effects to build reusable skills for garment unfolding. | [Project](https://whiteeurya.github.io/SkillGEM/) |
| 2026-12-15 | [RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation](https://arxiv.org/abs/2612.24939) | Reconstructs scenes into physics sandboxes where agents rehearse robot programs against formal task checks and retain validated repairs as reusable skills. | — |
| 2026-12-15 | [Mind the Cache: Agentic KV Memory Control for World Action Models](https://arxiv.org/abs/2612.24836) | Lets a vision-language agent write progress, selected past frames, and spatial cues into a world-action model's attention cache before action generation. | [Project](https://artificer-ai-lab.github.io/AMiND/) |
| 2026-12-15 | [Smoke Before Fire: Sequential VLA Failure Detection for Timely Robot-Use Agent Intervention](https://arxiv.org/abs/2612.24820) | Trains a resetting sequential monitor on ordered VLA action chunks with episode-level labels and uses its alarms to trigger robot-use-agent takeover. | — |
| 2026-12-15 | [Think, SteerACT, and Verify: Orchestrating Intent-Driven Robot Systems in Real Time](https://arxiv.org/abs/2612.24688) | Uses an on-demand vision-language planner for subgoals and asynchronous verification to advance tasks or clear stale action chunks while a fast controller executes. | — |
| 2026-12-15 | [CHIMERA: Compact Hybrid Intelligence for Precise Long-Horizon Robotic Assembly](https://arxiv.org/abs/2612.24612) | Uses a vision-language model to determine when furniture-assembly subtasks finish and combines learned motion, model-based control, and supervised residual corrections. | — |
| 2026-12-15 | [Done or Gone Wrong, at a Glance: An Online Judge for Closed-Loop Embodied Agents](https://arxiv.org/abs/2612.24607) | Trains a streaming 4B visual judge for subtask completion and failure, then uses its live judgments to support code-policy recovery and dynamic manipulation. | — |
| 2026-12-15 | [Knowing Where to Go: Generalizing Mobile Manipulation to Unseen Environments from a Single Video](https://arxiv.org/abs/2612.24470) | Uses a vision-language planner to infer subtasks and navigation targets from one video tour and guide a frozen mobile-manipulation policy in unseen layouts. | [Project](https://pairlab.github.io/know-where-to-go) |
| 2026-12-15 | [ARISE: Rehearsing Robot Actions with a Self-Evolving Stage-Structured Skill Tree](https://arxiv.org/abs/2612.24235) | Has a vision-language model preview and revise proposed end-effector trajectories using 3D queries and a reusable skill tree updated from rollouts. | — |
| 2026-12-15 | [UW-Evolve: Failure-Driven Recursive Evolution for Underwater Perception and Control](https://arxiv.org/abs/2612.23990) | Uses underwater execution failures to revise and verify perception and control harnesses around frozen foundation models. | — |
| 2026-12-15 | [ReScope-H: Breakpoint-Driven Minimal-Disruption Plan Repair for Heterogeneous Multi-Robot Collaboration](https://arxiv.org/abs/2612.23704) | Uses a dependency graph to bound a confirmed execution failure, then asks a language model for a local plan patch checked by an independent verifier. | — |
| 2026-12-15 | [SCALPEL: a SCoped Action-Level Patching and Evaluation Loop for Robot Code Policies](https://arxiv.org/abs/2612.23648) | Uses language-model agents to patch only the failed robot action and checks the change against the next action's preconditions and selected past successes. | — |
| 2026-12-15 | [Knowing How Far Is Not Knowing Which Way: Robotics Progress Ranking Model for Test-Time Steering](https://arxiv.org/abs/2612.23627) | Trains a progress scorer on rollouts branching from the same robot state and uses it to rank predicted futures before choosing an action. | — |
| 2026-12-14 | [AtomHarness: Atomic-Level Harnessing for Efficient Agentic Robots](https://arxiv.org/abs/2612.22959) | Breaks tasks into actions with checkable effects, dispatches them to analytical primitives or a frozen VLA, and calls an LLM agent for recovery when they fail. | — |
| 2026-12-14 | [Auto-Insert: A Code-as-Policies Framework for Contact-Rich Manipulation](https://arxiv.org/abs/2612.22108) | Constrains coding agents developing insertion controllers to fixed stages, calibrated perception-to-motion mappings, and phase-specific force checks. | [Code](https://github.com/dexmal/Auto-Insert) |
| 2026-12-14 | [Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents](https://arxiv.org/abs/2612.22791) | Adds a Bayesian harness that tracks grasp failure hypotheses, requests active wrist-camera checks, and searches locally for revised grasps. | [Code](https://github.com/DataArcTech/Bayesian-RUA) |
| 2026-12-14 | [Emerge-ICL: A Unified Interaction Context for Robot Use Agent System](https://arxiv.org/abs/2612.22199) | Shows a frozen multimodal agent previews of proposed VLA paths and execution history so it can select a prefix, correct it, or substitute a geometric motion. | — |
| 2026-12-14 | [FRAME: Fact-Grounded Reasoning and Arbitration for Multiple Embodied Agents on Edge Devices](https://arxiv.org/abs/2612.22655) | Uses shared observation and execution feedback to build compact local VLM contexts while coordinating dependencies and resource conflicts between embodied agents. | — |
| 2026-12-14 | [PRIORA: Integrating Multimodal Reasoning and Learned Action Priors for Generalist Robot Manipulation](https://arxiv.org/abs/2612.22936) | Gives a multimodal agent a shared interface for retaining, refining, or replacing motion proposals from an action foundation model. | — |
| 2026-12-14 | [Uni-StereoX: Metric Point Clouds as Shared State for Robot-Use Agents](https://arxiv.org/abs/2612.22483) | Builds a metric 3D point cloud from wrist-camera motion and exposes it as shared state for a language-model planner and robot controller. | — |
| 2026-12-14 | [AGCCD: Agentic Gripper and Controller Co-Design with Causal Failure Tracing](https://arxiv.org/abs/2612.23116) | Uses design agents to generate gripper mechanisms and executable controllers, then trace simulated failures to revise the mechanism or control program. | [Project](https://agentic-design.github.io/) |
| 2026-12-14 | [LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution](https://arxiv.org/abs/2612.22771) | Separates ongoing multi-user dialogue from a task agent that replans a robot's actions using visual observations, task memory, and goal checks. | — |
| 2026-12-14 | [Built for the Long Run: Sustained Mobile Manipulation under Incomplete Knowledge and Execution Uncertainty](https://arxiv.org/abs/2612.21816) | Uses a vision-language agent to query an updated spatial map, gather missing evidence, and recover when mobile manipulation deviates from its plan. | — |
| 2026-12-13 | [AGenCode: Agents Synthesize Generalizable Low-Level Code Policies for Dexterous Manipulation and Humanoid Control](https://arxiv.org/abs/2612.20951) | Uses coding agents to synthesize and revise closed-loop dexterous-hand and humanoid policies from simulated execution feedback. | — |
| 2026-12-13 | [APXInf-RACE: An Efficient Robot-Use Agent System via Cloud-Edge Collaboration from Routing Policy Search to Execution](https://arxiv.org/abs/2612.20788) | Searches cloud-edge routing configurations for robot-agent planning, periodic calls, and tool-error recovery, and compacts tool messages at runtime. | [Code](https://github.com/RLinf/APXinf-robo) |
| 2026-12-13 | [Nav-RUA: A Robot-Use Agent for Generalized Navigation Tasks](https://arxiv.org/abs/2612.20497) | Connects a frozen vision-language model to navigation tools and a persistent atlas of geometry and semantic keyframes shared across tasks. | — |
| 2026-12-13 | [RTGR: Request, Teach, Ground, and Reuse for Agentic Robot Skill Learning through Kinesthetic Teaching](https://arxiv.org/abs/2612.20904) | Requests kinesthetic teaching for failed motion segments and turns the demonstrated relative motion into reusable, observation-conditioned robot skills. | [Project](https://rtgr-robot.github.io/) |
| 2026-12-13 | [FleetAlign: Aligning Embodied Multi-Agent Systems against Compounding Gray Failure](https://arxiv.org/abs/2612.23083) | Evaluates sampled futures with a world model to revise decisions from language-model planners before physical errors compound across robot handovers. | — |
| 2026-12-12 | [Towards Physical Self-Augmentation in Agentic Robots: Artifact Creation for Everyday Interaction](https://arxiv.org/abs/2612.19868) | Demonstrates a home robot agent that co-designs removable attachments with a user and generates skills to use those attachments. | — |
| 2026-12-12 | [SHAPE: Scaling Collaborative Planning in LLM-Powered Heterogeneous Multi-Robot Systems](https://arxiv.org/abs/2612.19615) | Coordinates language-model-controlled heterogeneous robot teams through a shared task graph updated during execution and selective asynchronous notifications. | [Project](https://happyeureka.github.io/shape) |
| 2026-12-12 | [Self-Shot In-Context Learning for Robot-Use Agents](https://arxiv.org/abs/2612.20074) | Constructs and updates in-context demonstrations from completed gripper interactions in the agent's own rollouts, including episodes that ultimately fail. | [Project](https://ai-nuts.github.io/self-shot/) |
| 2026-12-12 | [Understanding Active Perception in MLLM-Based Robot Policies](https://arxiv.org/abs/2612.20083) | Lets a multimodal robot policy choose whether and where to request additional views, then use the new evidence in manipulation decisions. | — |
| 2026-12-11 | [Bri4Dge: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering](https://arxiv.org/abs/2612.19475) | A vision-language agent edits predicted 3D point trajectories, and a world model regenerates the forecast and decodes revised robot actions. | [Project](https://lol-png.github.io/bri4dge/) |
| 2026-12-11 | [ZETA-NAV: Zero-Shot Traversability-Aware Navigation for Uncertain Off-Road Environments](https://arxiv.org/abs/2612.18174) | Re-queries a vision-language model when the planned route crosses uncertain terrain and uses the updated terrain estimates with LiDAR to revise the navigation costmap. | — |
| 2026-12-11 | [Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation](https://arxiv.org/abs/2612.19032) | Uses a language-model planner to select manipulation subtasks from observations, then compiles imagined video into reusable plan memory for a feedback-driven VLA. | [Project](https://visual-thought-action-model.github.io/) |
| 2026-12-11 | [ViewFly: Semantic Viewpoint Goal Planning for Zero-Shot Aerial Vision-and-Language Navigation](https://arxiv.org/abs/2612.17877) | Uses a vision-language model to select target subgoals and verify arrival views at specific events while a geometric controller handles navigation. | — |
| 2026-12-11 | [PLAMI: Efficient Robot Agents for Long-Horizon Manipulation](https://arxiv.org/abs/2612.19034) | Uses execution reports and visual summaries to decide whether to retry a frozen VLA or intervene through direct robot control. | [Project](https://www.di.ens.fr/willow/research/plami/) |
| 2026-12-11 | [TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation](https://arxiv.org/abs/2612.18284) | Lets a vision-language model select visual waypoints while a geometric controller executes navigation without additional learned perception modules. | [Project](https://genie-universal-algorithm.github.io/TERN/) |
| 2026-12-11 | [One More Look and It'll Explode: LLM-Controlled Robots Lose Reachable Goals Before They Look Again](https://arxiv.org/abs/2612.18240) | Tests a command override that preserves goals reachable after the first move when a language-model controller must act before obtaining another observation. | — |
| 2026-12-11 | [SAFARI: Target-Adaptive Search over Functional Regions for Zero-Shot Object Navigation](https://arxiv.org/abs/2612.18237) | Uses a vision-language model to prune exploration frontiers and select objects to revisit from closer viewpoints. | [Project repository](https://github.com/Kaibooo/SAFARI) |
| 2026-12-11 | [VENOM: A Persistent Embodied Agent with Continuous Presence, Multi-Horizon Tasks, and Evidence-Preserving Memory](https://arxiv.org/abs/2612.18131) | Runs perception, dialogue, and robot actions asynchronously so an agent can revise one step without dropping the broader goal or accepting stale feedback. | [Code](https://github.com/MadeAgents/VenomAgent) |
| 2026-12-11 | [ReCaP: Resumable Code as Policy with On-Demand LLM Recovery](https://arxiv.org/abs/2612.17848) | Runs compiled robot skills by default and invokes a language model on disruption before resuming the interrupted program from explicit state. | — |
| 2026-12-10 | [UruBots RoboCup@Home 2027 Team Description Paper](https://arxiv.org/abs/2612.17670) | Validates plans proposed by an onboard language model before executing them and gates actuator updates on fresh hardware feedback. | [Code](https://github.com/UruBots/robbie-at-home) |
| 2026-12-10 | [Unified-RUA: Unifying Multimodal Reasoning and Continuous Trajectory Generation in a Robot-Use Agent](https://arxiv.org/abs/2612.16356) | Uses one vision-language model to choose between reasoning with tools and decoding a continuous action chunk in parallel. | — |
| 2026-12-10 | [From My Robot to Yours: Turning Local Experience into Transferable Robot Skills](https://arxiv.org/abs/2612.17072) | OpenSauce uses coding agents to distill robot debugging experience into reusable skills and adapt them through platform-specific tools. | [Project](https://robot-opensauce.github.io/) |
| 2026-12-10 | [REVEAL: Agentic In-Hand Manipulation for Visual Exploration](https://arxiv.org/abs/2612.16866) | Uses a vision-language agent to choose object rotations and inspect the resulting views while a local policy tracks and holds the object. | [Project](https://reveal-inhand.github.io/) |
| 2026-12-10 | [ReasonGrasp: Grounded Vision-Language Reasoning for Constraint-Aware and Multi-Stage Task-Oriented Grasping](https://arxiv.org/abs/2612.16436) | Uses vision-language reasoning to plan pre-grasp operations and choose among geometrically generated grasp candidates shown on the scene image. | — |
| 2026-12-10 | [Interactive Navigation for Open-Vocabulary Object Goals in Cluttered Environments](https://arxiv.org/abs/2612.16268) | Uses language models to select search landmarks and vision-language reasoning to decide when to move obstacles, updating the map after failed attempts. | — |
| 2026-12-10 | [LabFixer: A Policy-Agnostic Execution Framework for Reliable Embodied Manipulation in Biomedical Laboratories](https://arxiv.org/abs/2612.16223) | Uses vision-language grounding and independent execution checks to realign an end effector at task boundaries without retraining the base policy. | — |
| 2026-12-10 | [Spatially-Grounded Lifelong Memory for Safe Task Planning of Embodied Agents](https://arxiv.org/abs/2612.16165) | Retrieves spatially anchored memories of hazards and feeds the resulting risk explanations to a vision-language planner for replanning. | — |
| 2026-12-10 | [BodyHarness: An Efficient Path Toward General-Purpose Humanoid Autonomy](https://arxiv.org/abs/2612.16041) | Uses a vision-language planner to invoke humanoid motor experts and revise proposed actions after a world-model preview on precision subtasks. | — |
| 2026-12-09 | [PRUDENT-Nav: A Deliberative Harness for Reliable Lifelong Embodied Navigation](https://arxiv.org/abs/2612.14496) | Uses a frozen vision-language model to select inspection viewpoints, verify arrivals with fresh observations, and replan after failed checks. | — |
| 2026-12-09 | [SpecRUA: Speculative Robot-Use Agents](https://arxiv.org/abs/2612.14929) | Runs predicted read-only tool calls during reasoning and prepares follow-up queries during motion, completing them against fresh observations. | — |
| 2026-12-09 | [MobileRUA: An Agent Framework for Household Mobile Manipulation](https://arxiv.org/abs/2612.14377) | Uses reachability overlays, online mapping, and two levels of action primitives to connect a vision-language planner to household mobile manipulation. | [Code](https://github.com/kaname-madoka18/MobileRUA) |
| 2026-12-09 | [RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding](https://arxiv.org/abs/2612.15093) | Separates event-driven skill selection, attention-probe target tracking, and a programmed control loop for manipulation under moving targets. | [Project](https://robolive-latent2target.github.io/) |
| 2026-12-09 | [Dataset as Policy: Generalizing Dexterity through Agentic Composition](https://arxiv.org/abs/2612.14378) | Uses a coding agent to compose contact motions from demonstrations and adapt them to new tasks with stereo vision and fingertip touch. | [Project](https://jingliangli.com/DaP/) |
| 2026-12-09 | [When and What to Query in Robot Task Planning under Partial Observability](https://arxiv.org/abs/2612.14322) | Uses uncertainty about the current robot state to choose when to ask for feedback and what to ask before continuing the plan. | — |
| 2026-12-08 | [FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues, Quick Preemption, and Queue-Level RL](https://arxiv.org/abs/2612.13580) | Queues short actions that a visual monitor can interrupt, then trains a compact planner to complete tasks with fewer calls and steps. | — |
| 2026-12-08 | [Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448) | Connects coding agents to robots through ROS 2 and turns interaction experience into reusable skills or standalone control programs. | [Project](https://kinex-agent.org/) · [Code](https://github.com/stacx-lab/kinex) |
| 2026-12-08 | [GraphGit: A Robotic Manipulation System with Scene-Graph Memory and Checkable World Modeling](https://arxiv.org/abs/2612.13192) | Records scene changes as typed graph commits, proposes the next subgoal for a VLA, and checks it against observed changes. | — |
| 2026-12-08 | [Agentic Progress Estimation for Robotic Tasks](https://arxiv.org/abs/2612.13848) | Coordinates vision-language agents that check gripper motion, object state, and contact to detect failures and select where a frozen robot policy should resume. | [Project](https://mlnha.github.io/agentic-progress-estimation/) |
| 2026-12-08 | [Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations](https://arxiv.org/abs/2612.13810) | Uses prediction discrepancies and subgoal completion to call a vision-language planner while a faster perception-action loop executes delegated skills. | — |
| 2026-12-08 | [PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies](https://arxiv.org/abs/2612.12919) | Translates an agent's tool-grounded selections of targets and task phases into constraints for a frozen policy before executing short action prefixes. | — |
| 2026-12-08 | [Observation-Guided Coordination of Geometry and Local VLA Policies for Long-Horizon Manipulation](https://arxiv.org/abs/2612.12633) | Uses a code-writing planner and visual checks to hand off control between geometric tools and a local VLA during extraction and placement. | — |
| 2026-12-07 | [ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | Converts tactile images into compact physical states that a vision-language model or generated policy can use during manipulation. | [Project](https://jaewony-agilab.github.io/ToaSt/) |
| 2026-12-07 | [RUAcc-3D: Toward Practical Robot-Use Agents via Chip and Harness Co-Design](https://arxiv.org/abs/2612.11103) | Pairs a simulated low-latency accelerator with robot tools that compute geometry from observations and check action feasibility before execution. | — |
| 2026-12-07 | [CARIO: Coding Agents for Long-Horizon Mobile Manipulation](https://arxiv.org/abs/2612.10357) | Lets a general coding agent use observations and execution results to choose tools or write programs in a persistent mobile manipulation session. | [Project](https://www.dstarai.com/cario/) |
| 2026-12-07 | [Rehearse, Then Act: Safe, Constrained Long-Horizon Manipulation with a Digital Twin](https://arxiv.org/abs/2612.12095) | Checks vision-language-model-generated robot programs in a digital twin and searches alternative sequences when they violate spatial or timing constraints. | — |
| 2026-12-07 | [DexRUA-Zero: Spanning Dexterous Manipulation via Agent-Explored Skill Bases for Zero-Shot Generalization](https://arxiv.org/abs/2612.10606) | Builds reusable dexterous skills through simulation exploration, then lets a vision-language agent select and call those fixed programs on new tasks. | — |
| 2026-12-05 | [LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation](https://arxiv.org/abs/2612.08956) | Lets a vision-language reasoner delegate navigation subgoals to a short-chunk policy and use execution reports to replan or backtrack. | [Project](https://yangning-k.github.io/LoopVLN/) · [Code](https://github.com/Yangning-k/LoopVLN_Code) |
| 2026-12-05 | [SEER: State-Estimated Event-Triggered Replanning for Frozen Robot Foundation Models](https://arxiv.org/abs/2612.09158) | Calls a frozen vision-language planner when an estimated goal predicate changes or observed object motion deviates from its prediction. | — |
| 2026-12-04 | [SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860) | Lets a vision-language model specify motion objectives and constraints, then revise them when local adjustments no longer improve execution. | — |
| 2026-12-04 | [Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work](https://arxiv.org/abs/2612.06958) | Connects a coding agent to robot capabilities through a bidirectional protocol, combining policy guidance and physical feedback with resumable task state. | — |
| 2026-12-03 | [Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents](https://arxiv.org/abs/2612.05002) | Uses explicit geometric instructions and action verification to narrow the choices available to open-weight robot agents. | [Code](https://github.com/Harbara-Ai/ManipISA) |
| 2026-12-03 | [Context-Aware Failure Recovery for Long-Horizon Agentic Robot Task Execution](https://arxiv.org/abs/2612.06597) | Connects a vision-language task planner to validated primitives and uses structured failure context to choose a local correction, a new plan, or termination. | — |
| 2026-12-02 | [Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation](https://arxiv.org/abs/2612.04330) | StageCraft reconstructs a task-relevant 3D scene and rehearses candidate motions in a resettable environment. | [Code](https://github.com/yy-yi/StageCraft) |
| 2026-12-02 | [ANCHOR: An Executive Runtime Harness for Zero-Shot Vision-Language Navigation and Mobile Manipulation](https://arxiv.org/abs/2612.02981) | Runs VLM decisions through typed robot actions, maintains execution state outside the model, and checks visual grounding before motion and outcomes afterward. | — |
| 2026-12-02 | [OrganizeIt: Compiling Generated Images into Tidy Tabletop Arrangements](https://arxiv.org/abs/2612.04581) | Turns a vision-language model's object arrangement into a robot-executable program by coupling relations from a generated preview with metric pose estimates. | — |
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
| 2026-11-10 | [LEASH: Stay Safe in Agentic Robotics](https://arxiv.org/abs/2611.14115) | Uses camera-grounded gates to review tasks, actions, and irreversible steps, and evaluates the harness with RoboRisk in simulation and on a physical robot. | [Code](https://github.com/zhuqinfeng1999/LEASH) · [Project](https://zhuqinfeng1999.github.io/LEASH/) |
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
| 2026-12-16 | [GigaBrain-R0: Recursive Self-Improvement-Empowered Online RL for Precise Robotic Manipulation](https://arxiv.org/abs/2612.26856) | Uses a frozen language-model supervisor to judge outcomes, reset real-robot scenes, and handle exceptions while a lightweight controller learns online. | — |
| 2026-12-16 | [Fast Monitor, Slow Agent: Learning Phase-Aware Monitors for Robot Code Policies via Dynamically Stratified GRPO](https://arxiv.org/abs/2612.26338) | Trains a phase-aware monitor with stratified GRPO to request pauses in generated robot programs so an agent can resume, revise, or stop execution. | — |
| 2026-12-15 | [Lumo-2-PT: Post-Training Lumo-2 for Fine-Grained Language Control](https://arxiv.org/abs/2612.23741) | Post-trains a VLA with action-type sampling adjusted by validation loss and demonstrates an LLM planner issuing fine-grained commands to it for shelving. | — |
| 2026-12-14 | [Emerge-Harness: Harnessing Skill-Specialized VLA for Robot Use Agent System](https://arxiv.org/abs/2612.22178) | Trains skill-specific VLA experts on labeled demonstration segments and lets a high-level agent compose them, then updates individual experts with collected skill rollouts. | — |
| 2026-12-14 | [Policy-Conditioned Agentic Teaching: LLMs as Teachers that Improve VLA Performance at the Competence Frontier](https://arxiv.org/abs/2612.21809) | Uses an LLM teacher to repair failures conditional on a VLA student's rollouts, then re-executes and verifies the corrections as training demonstrations. | — |
| 2026-12-14 | [Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment](https://arxiv.org/abs/2612.22941) | Turns robot trajectories into replay-verified action dialogues for continued pretraining, supervised fine-tuning, and agentic RL in a model that directly emits robot pose targets. | [Code](https://github.com/manyuan97/spar) |
| 2026-12-14 | [Think Faster, Act Better: Scaling Down Tool-Free Robot-Use Agents](https://arxiv.org/abs/2612.21840) | Combines trajectory SFT, online reinforcement learning, and test-time context management for a compact robot-use agent that outputs actions without external tools. | — |
| 2026-12-14 | [Agentic Controller Design from Quantitative and Natural-Language Feedback](https://arxiv.org/abs/2612.22550) | Uses a coding agent to revise controller configurations from operator feedback and closed-loop measurements, including for dexterous in-hand reorientation. | [Code](https://github.com/my-rice/acta-agentic-control) |
| 2026-12-14 | [WorldEdit: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them](https://arxiv.org/abs/2612.21440) | Uses language-model agents to propose robot-policy weight edits and a differentiable world model to rank and refine them before simulator tests. | — |
| 2026-12-14 | [Semi-Privileged Critics for Real-World RL](https://arxiv.org/abs/2612.23433) | Uses a vision-language model to verify subtask completion and extract progress attributes for the critic during real-robot reinforcement learning, without giving those attributes to the action policy. | [Project](https://spc-rl.github.io/) |
| 2026-12-12 | [DemoEvo: Agentic Evolution beyond a Single Human Demonstration toward Deployable Robot Skills](https://arxiv.org/abs/2612.19550) | Uses a coding agent to refine a robot program from one demonstration across simulated layouts, then distills edits and outcomes into reusable skills for an online agent. | — |
| 2026-12-11 | [Sim-to-Real Policy Repair using Weight-Space Programming](https://arxiv.org/abs/2612.17806) | Uses a language model to diagnose deployment failures from rollout logs and directly edit robot-policy weights without gradient updates. | [Prompts and logs](https://github.com/MinahilRaza/sim2realwsp_logs) |
| 2026-12-11 | [Thinker-RSI: A Self-Improving Agentic Harness for Humanoid Robot](https://arxiv.org/abs/2612.18668) | Orchestrates humanoid skills with a reasoning agent and uses execution feedback to refine both the harness and its underlying policies. | — |
| 2026-12-11 | [Closed-Loop Symbolic Cost Learning for Bimanual Trajectory Optimization](https://arxiv.org/abs/2612.18632) | Uses a language model to refine executable symbolic costs for a bimanual planner from closed-loop rollout feedback. | — |
| 2026-12-11 | [Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](https://arxiv.org/abs/2612.18627) | Trains a compact vision-language agent on a structured action-and-feedback interface and uses overlapping cloud and edge execution to shorten control turns. | [Serving runtime](https://github.com/RLinf/RUAInfer) |
| 2026-12-11 | [CoGrow: Agentic Co-Evolution for Mastering Long-Horizon Tasks](https://arxiv.org/abs/2612.18192) | Uses execution feedback to identify weak skills and alternates targeted reinforcement learning with revisions to a coding agent's planning interface. | [Project repository](https://github.com/PKU-VaLuE-Lab/CoGrow) |
| 2026-12-11 | [Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice](https://arxiv.org/abs/2612.18043) | Uses coding agents to improve assembly recovery programs and uses simulation and deployment feedback to update which failures to practice. | [Project](https://repract.github.io/) |
| 2026-12-10 | [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172) | Trains a robot-use agent to emit executable Python with short line-level annotations that preserve context not expressed by the code. | [Harness code](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Coder) |
| 2026-12-10 | [CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies](https://arxiv.org/abs/2612.16912) | Uses agent-written programs to start reinforcement learning, then distills teacher demonstrations and corrections into visuomotor policies for mobile bimanual manipulation. | [Code](https://github.com/123qwedsa123/CodeScaff) · [Project](https://123qwedsa123.github.io/CodeScaff/) |
| 2026-12-09 | [Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use](https://arxiv.org/abs/2612.15470) | Trains a vision-language model with simulation rewards to generate executable motion chunks from current images and execution receipts. | [Project](https://manifoldai-research.github.io/phycoder/) |
| 2026-12-09 | [Steer-S1: Scaling World-Action Models via Steerability Pretraining](https://arxiv.org/abs/2612.15277) | Pretrains a world-action model to follow subtask text, target boxes, and motion cues supplied by an external vision-language planner. | — |
| 2026-12-08 | [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) | Uses execution feedback to refine a coding agent's instructions and tools with fixed model weights, then packages them as reusable skills. | [Project](https://robota-ai.github.io/robota-rsi/) |
| 2026-12-08 | [CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation](https://arxiv.org/abs/2612.13474) | Uses an agentic teacher to try reversible local repairs, hand control back to the policy, and turn successful recoveries into training data. | — |
| 2026-12-07 | [R²SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents](https://arxiv.org/abs/2612.11024) | Uses completed episodes to revise and test reusable robot instructions and Python tools while keeping the models fixed. | — |
| 2026-12-07 | [Code as DAgger: Teaching Robot Policies to Recover through Agentic Coding](https://arxiv.org/abs/2612.10332) | Compiles rollout failures into a reusable program that introduces perturbations and collects corrective demonstrations without further agent calls. | [Project](https://shunkaizhou.github.io/code-as-dagger/) |
| 2026-12-05 | [Social Harness: Continual Self-Improvement for Robot Social Intelligence](https://arxiv.org/abs/2612.08766) | Uses recorded physical robot interactions and a vision-language reviewer to test proposed harness changes before deploying an updated version. | — |
| 2026-12-04 | [AgentHOI: A Promptable Agentic Framework for Robust Humanoid-Object Interaction](https://arxiv.org/abs/2612.07435) | Uses a language model to build and verify state-feedback programs that compose a frozen humanoid controller's behaviors into reusable skills. | [Project](https://agenthoi.github.io/) |
| 2026-12-03 | [Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021) | Reduces inference latency with concise expert trajectories, 3D perception tools, and reinforcement learning in simulation. | [Project](https://roboterax.github.io/Fast-RUA/) · [Code](https://github.com/roboterax/Fast-RUA) |
| 2026-12-03 | [Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://arxiv.org/abs/2612.06252) | Uses policy rollouts to identify failures and iteratively revise the robot programs that generate imitation-learning demonstrations. | [Project](https://xinyuezhu.com/agentic-data-curation/) · [Code](https://github.com/XinyueZhuXY/agentic-data-curation) |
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
| 2026-12-16 | [MOSAIC: Benchmarking Late-Bound Robotic Manipulation](https://arxiv.org/abs/2612.27226) | Benchmarks manipulation after a delayed task instruction and compares retrieval of action-relevant visual history, including selection by an external reasoning agent. | [Project](https://yty101.github.io/mosaic/) |
| 2026-12-16 | [RoboRookie: Benchmarking Embodied Manipulation in Realistic Hidden-State Search Tasks](https://arxiv.org/abs/2612.26252) | Tests whether multimodal agents can jointly inspect occluded scenes, manipulate with two arms, and decide when to stop without knowing the target count. | [Code](https://github.com/Elvin-yk/RoboRookie) |
| 2026-12-16 | [Where Does Cluttered Manipulation Stand? A Six-Paradigm SOTA Audit on FetchBench++](https://arxiv.org/abs/2612.25782) | Audits cluttered retrieval across classical, learned, and robot-use-agent pipelines using exact mesh collision checks and controlled interface comparisons. | [Code](https://github.com/IRMVLab/fetchbench-protocol) |
| 2026-12-16 | [RoboQuiz 1.0: Towards General Physical Agents](https://arxiv.org/abs/2612.25717) | Compares VLM reasoning, foresight, and robot execution across four tracks and tests interface revisions with frozen executors. | — |
| 2026-12-15 | [RUABench: A Real-Time Dynamic Manipulation Benchmark for Robot-Use Agents](https://arxiv.org/abs/2612.25287) | Binds simulation time to wall-clock inference across four timing modes to evaluate robot-use agents on 73 dynamic manipulation configurations. | [Code](https://github.com/RLinf/RUABench) · [Project](https://ruabench.github.io/) |
| 2026-12-15 | [RoboRSIBench: Benchmarking Recursive Self-Improvement in Embodied Agents](https://arxiv.org/abs/2612.25122) | Separates practice from single-attempt testing to measure whether embodied agents transfer learned skills to new simulated tasks rather than memorize rehearsals. | [Project](https://scalelab-evolve.github.io/roborsibench.github.io) |
| 2026-12-15 | [NavMoments: Benchmarking Open-World Navigation Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.25045) | Evaluates vision-language models on step-level navigation choices and progress checks using real recordings, simulation, and traversability annotations. | — |
| 2026-12-15 | [Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action](https://arxiv.org/abs/2612.24106) | Uses simulated Push-T to evaluate and train multimodal language models to issue manipulation actions in visually specified coordinate frames. | — |
| 2026-12-14 | [Bridging the Reachability-Completion Gap in Active UAV Vision-Language Navigation: A Benchmark and Framework](https://arxiv.org/abs/2612.22279) | Pairs an inspection benchmark that separates arrival from evidence acquisition with a vision-language agent triggered for recovery and final evidence checks. | — |
| 2026-12-14 | [CapabilityBench: A Persistent-Life Benchmark for Embodied Agent Capabilities](https://arxiv.org/abs/2612.23203) | Tests language-model agents in a persistent household simulator where manipulation, memory, and timed decisions share a changing environment. | — |
| 2026-12-14 | [What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models](https://arxiv.org/abs/2612.23105) | Varies what a vision-language planner tells a VLA to test which perception, knowledge, memory, and prediction cues improve execution. | — |
| 2026-12-14 | [A Controlled Evaluation of Memory Architectures for Embodied Long-Horizon Planning](https://arxiv.org/abs/2612.21549) | Holds the language-model agent fixed in text-based ALFWorld to compare how knowledge graphs, procedures, and a structured wiki guide household task execution. | [Code](https://github.com/csiro-robotics/embodied-memory-harness) |
| 2026-12-12 | [Tabletop Benchmarks Hide the Gap: Evaluating Frontier LLMs on Real Humanoids and Dexterous Hands](https://arxiv.org/abs/2612.19531) | Evaluates frontier language-model agents through real robot tools on 18 tasks spanning tabletop, humanoid, and dexterous-hand platforms. | [Project](https://current-robotics.com/currentdojo) |
| 2026-12-11 | [Beyond Task Success in Language-Conditioned Robotics](https://arxiv.org/abs/2612.18169) | Compares how language-model-generated cost programs steer simulated closed-loop robot motion and whether rank-based selection improves instruction adherence. | — |
| 2026-12-10 | [What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?](https://arxiv.org/abs/2612.17522) | Evaluates GPT-6-Astra as a robot policy through a shared observation and action interface across 14 simulation benchmarks without benchmark-specific prompt tuning. | [Code](https://github.com/starVLA/starRoboEval) |
| 2026-12-10 | [PhAIL: Real-Robot Policy Benchmarking from First Principles](https://arxiv.org/abs/2612.16633) | Compares zero-shot language-model agents, robot policies, and teleoperators on shared physical setups while accounting for task difficulty and session variation. | [Leaderboard](https://phail.ai/) |
| 2026-12-10 | [The Vase Test: When Honest Work Fails the Check in Robot-Use Agents](https://arxiv.org/abs/2612.17223) | Evaluates whether tool-using language models meet simulated manipulation goals without unwanted outcomes, and whether agents report those outcomes. | [Code and data](https://github.com/freddefokue/vase-test) |
| 2026-12-09 | [RoboExam: A Shared-Task Benchmark for Robotic Components and Systems](https://arxiv.org/abs/2612.15228) | Tests perception, prediction, execution, and recovery on shared tasks, including matched replays of how language-model planners use action previews. | [Dashboard](https://roboexam.github.io/__public_latest_087d029/) |
| 2026-12-09 | [Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work](https://arxiv.org/abs/2612.15352) | Benchmarks tool-using robot agents across ten simulated workdays per workplace and compares feedback from a simulated user with physical-state verification. | [Project](https://www.robot-daily-exam.com/) |
| 2026-12-07 | [e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501) | Pairs visual capability probes with bimanual execution in the same episode to locate gaps between understanding and action. | [Project](https://bbbbhua1.github.io/e2RUA-page/) · [Code](https://github.com/roboquiz/roboquiz) |
| 2026-12-07 | [RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks](https://arxiv.org/abs/2612.10561) | Uses a shared mid-level action interface to test active perception, memory, physical reasoning, verification, and recovery in simulation. | — |
| 2026-12-07 | [ELLSA-Bench: Towards Omnimodal Benchmarking of Closed-Loop Human-Scene-Robot Interaction](https://arxiv.org/abs/2612.11226) | Tests how robot agents coordinate observation, speech, and physical actions while responding to new human cues and interruptions in simulation. | [Data](https://huggingface.co/datasets/ZhangRR227/ELLSA-Bench) |
| 2026-12-05 | [RoboMetriX: Benchmarking Metric-Constrained Manipulation for Vision-Language Models](https://arxiv.org/abs/2612.08560) | Pairs interactive metric questions with robot execution in matched scenes to test whether models can act on numerical manipulation constraints. | — |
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

- **2026-12-17** Added 19 papers on real-time evaluation, streaming execution, intervention monitors, and feedback-driven robot learning.
- **2026-12-17** Added three papers on coordinate-grounded robot actions, embodied-agent memory, and vision-language feedback for real-robot training.
- **2026-12-16** Added six papers on scoped code repair, motion selection, interactive execution, and policy adaptation.
- **2026-12-16** Added 20 papers on sequential failure monitoring, action rehearsal, plan repair, and evaluation of robot-agent decisions.
- **2026-12-16** Added two papers on inspection evidence and agent-designed attachments for home robots.
- **2026-12-15** Added 21 papers on robot-agent execution and recovery, reusable skills, model training, and real-robot evaluation.
- **2026-12-15** Added two papers on uncertainty-triggered navigation feedback and repairing deployed robot policies through direct weight edits.
- **2026-12-15** Added Thinker-RSI and starRoboEval, covering experience-driven humanoid skill orchestration and evaluation through a shared robot interface.
- **2026-12-14** Added VTA and ViewFly, covering agent-guided video plans and event-triggered viewpoint verification.
- **2026-12-14** Added LEASH and its RoboRisk benchmark for camera-grounded safety checks in robot-use agents.
- **2026-12-14** Added twelve papers on selective recovery, low-latency robot agents, cost learning, and evaluating instruction adherence.
- **2026-12-13** Added nine papers on event-triggered replanning, recovery data, reusable skills, and interactive robot-agent benchmarks.
- **2026-12-13** Added nine papers on querying under uncertainty, navigation feedback, VLA guidance, and learned or reusable robot-use tools.
- **2026-12-13** Added four papers on progress verification, composable dexterous skills, event-driven planning, and continual agent evaluation.
- **2026-12-12** Added ten papers on transferable robot skills, active visual exploration, execution feedback, and agent evaluation.
- **2026-12-12** Added PyRUA-Coder and PRUDENT-Nav, covering executable robot code and navigation that verifies arrivals.
- **2026-12-12** Added four papers on unified reasoning and action, speculative tool calls, mobile manipulation, and real-robot benchmarking.
- **2026-12-12** Added diagrams of the robot-use loop, related concepts, and three technical paths.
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
