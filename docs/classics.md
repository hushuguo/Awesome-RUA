# Foundations and selected papers

[Home](../README.md) · [Paper index](../README.md#papers) · [Community impact](community.md)

These studies trace how robot-use agents choose and execute actions, from selecting predefined skills to writing programs or learning to predict poses. The later entries examine what agents can reuse and how they recover from failures.

## Reading routes across years

Choose a route by the question you want to answer. The year on each paper is its first arXiv submission year. Later work may use a different interface or evaluation setting, so compare the setup before comparing scores.

| Question | Follow this route |
| --- | --- |
| **What should a model output?** | [SayCan (2022)](https://arxiv.org/abs/2204.01691) selects from named skills. [Code as Policies (2022)](https://arxiv.org/abs/2209.07753) composes a program. [RoboCodeX (2024)](https://arxiv.org/abs/2402.16117) trains multimodal code generation. [OpenRUA (2026)](https://arxiv.org/abs/2610.02459) gives a coding agent a native ROS 2 workspace. |
| **How does feedback change the next action?** | [Inner Monologue (2022)](https://arxiv.org/abs/2207.05608) feeds success signals and scene descriptions into planning. [ASPIRE (2026)](https://arxiv.org/abs/2607.00272) tests and retains program repairs. [RoboVerify (2026)](https://arxiv.org/abs/2611.40769) chooses recovery actions from geometric evidence. |
| **When do skills transfer?** | [LIBERO (2023)](https://arxiv.org/abs/2306.03310) measures knowledge transfer across simulated tasks. [ReKep (2024)](https://arxiv.org/abs/2409.01652) uses relational keypoint constraints. [LIBERO-PRO (2025)](https://arxiv.org/abs/2510.03827) adds distribution shifts. [PEAR (2026)](https://arxiv.org/abs/2611.18562) studies simulation training and transfer to a physical dual-arm robot. |
| **What makes a result believable?** | [CaP-X (2026)](https://arxiv.org/abs/2603.22435) varies action abstractions and feedback. [RoboDojo (2026)](https://arxiv.org/abs/2607.04434) provides simulation and physical-robot tasks. [OpenCaP (2026)](https://arxiv.org/abs/2612.02930) audits observations, silent failures, and evaluation details. |
| **Can the agent meet a real-time control deadline?** | [Fast-RUA (2026)](https://arxiv.org/abs/2612.06021) studies post-training for lower inference latency. [Thinking Faster (2026)](https://arxiv.org/abs/2612.06920) makes fast dynamics and the control clock explicit. [FlashRUA (2026)](https://arxiv.org/abs/2612.13580) studies queued actions and preemption. |

For experiment details, see [the evaluation checklist](evaluation.md#compare-two-results). Compare projects in the [implementation guide](resources.md#compare-implementations-by-interface).

## SayCan

**Select a skill with language and test its feasibility with a value function.** SayCan gives each predefined skill two scores. A language model estimates how useful the skill is to the task, and a learned value function estimates how likely the skill is to succeed in the current state. The system chooses and executes one skill, then scores the options again.

When reading the real-robot experiments, start with the skill library and the value functions. They determine which actions the system can take and which conditions it can recognize as feasible. They also help distinguish a planning mistake from a skill execution failure. Code as Policies gives the model a different interface. It can compose calls, add branches, and compute parameters. [arXiv](https://arxiv.org/abs/2204.01691) · [CoRL proceedings](https://proceedings.mlr.press/v205/ichter23a.html)

## Inner Monologue

**Feed execution results back into planning.** The authors express success signals, scene descriptions, and human input as language so the model can revise its plan during manipulation.

When comparing feedback settings, check what supplies the success signals and scene descriptions in each one. Two systems may produce equally plausible initial plans. Their eventual success can depend on whether they detect a missed grasp, a shifted object, or an unfinished step. [arXiv](https://arxiv.org/abs/2207.05608) · [CoRL proceedings](https://proceedings.mlr.press/v205/huang23c.html)

## Code as Policies

**Write the robot policy as an executable program.** Given a few examples of language instructions and their corresponding programs, the model turns a new task into API calls, geometric calculations, branches, and loops. Hierarchical code generation lets the model define missing helper functions recursively.

In the examples, look for sensor feedback that the program handles locally and for points where the model gets called again to write new behavior. The supplied detectors, control primitives, and coordinate conventions determine where the generated policies can run. [arXiv](https://arxiv.org/abs/2209.07753) · [Project](https://code-as-policies.github.io/) · [Blog notes](blogs.md#robots-that-write-their-own-code)

## VoxPoser

**Connect language and motion planning with spatial value maps.** A language model writes code that calls vision interfaces and expresses goals such as approach, avoidance, and target orientation as 3D value maps. A planner uses those maps to compute an end-effector trajectory.

In the method diagram, trace how visual observations of targets and obstacles become 3D costs. This helps you tell whether an error comes from the interpretation of a spatial relation, visual localization, or trajectory optimization. Read it alongside Code as Policies to see how generated programs can compose discrete skills and define goals for continuous motion. [arXiv](https://arxiv.org/abs/2307.05973) · [Project](https://voxposer.github.io/)

## CaP-X

**Compare action abstractions, execution feedback, and test-time computation in one framework.** CaP-Gym gives generated code a manipulation environment to interact with. CaP-Bench varies the perception inputs, the level of abstraction in the action primitives, and the interaction settings.

Start by checking which perception and control primitives each model receives and how many turns it gets per episode. The authors report that handcrafted abstractions affect success rates, and that multi-turn feedback and skill synthesis can recover some of the lost performance when those abstractions are removed. OpenRUA later used CaP-Bench with a native ROS 2 interface. Check the settings in both papers before comparing their results. [ICML 2026 proceedings](https://proceedings.mlr.press/v306/fu26u.html) · [arXiv](https://arxiv.org/abs/2603.22435) · [Code](https://github.com/capgym/cap-x) · [OpenRUA paper](https://arxiv.org/abs/2610.02459)

## Agent as Policy

**Let a general-purpose coding agent write and revise policies on a physical robot.** The agent reads the scene, writes control programs, issues motion commands, and adjusts them using physical feedback. The paper demonstrates tasks such as building a block structure from a goal image and folding a towel with two arms.

The authors report success rates of at least 80% in seven of eight task configurations. They also study how reusing saved programs shortens execution on repeated trials. Read the first-attempt results and the results after experience reuse separately to estimate the costs of initial deployment and repeated work. [arXiv](https://arxiv.org/abs/2609.12541) · [Project](https://agent-as-policy-2026.github.io/) · [Code](https://github.com/agent-as-policy-2026/agent-as-policy)

## An Unexpected Robot Policy

**Connect a general-purpose model directly to a low-level action interface.** The RoboProbe team gives three language models visual observations and applies the same action post-processing across 42 simulated RoboDojo tasks. Astra does well on tasks that rely on semantic understanding and struggles with precision, dynamic control, and complex bimanual coordination.

Read the average success rate, RoboDojo Score, and trials per task as separate measures. Astra ran 2,100 trials, and the paper reports the budgets for the other models. JustRUA later varied observation history, action duration, and geometric inputs to examine how much the interface contributes. [arXiv](https://arxiv.org/abs/2609.24170) · [Author report](https://roboprobe.org/blog/gpt-6-astra-eval/) · [JustRUA](https://arxiv.org/abs/2611.16009)

## OpenRUA

**Give an off-the-shelf coding agent a native ROS 2 workspace.** The model uses the terminal to read sensor data, writes perception or control clients for the task, and revises its programs from feedback. The authors observe agents writing their own closed-loop scripts in simulation benchmarks such as CaP-Bench and LIBERO-PRO.

Check what documentation, sensors, and low-level controller interfaces the workspace exposes. These define what an agent can do under the zero-shot simulation setup. A physical deployment would also need to verify calibration, contact feedback, latency, and low-level controller behavior. [arXiv](https://arxiv.org/abs/2610.02459) · [Code](https://github.com/terminalworld/OpenRUA) · [Blog notes](blogs.md#what-is-a-robot-use-agent)

## PEAR

**Train a reasoning model to predict end-effector poses with reinforcement learning in simulation.** The open-weight model reasons from observations and produces the next end-effector action. The authors train it with simulated rewards and evaluate transfer to new tasks and a physical dual-arm robot.

The paper reports 60% success for the trained model on the physical dual-arm trials. The base model succeeded in none of the same trials. The real-robot trials measure transfer, the LIBERO learning curve measures gains during training, and the LIBERO-PRO experiments test adaptation to task changes. [arXiv](https://arxiv.org/abs/2611.18562) · [Project](https://mit-han-lab.github.io/pear-blog/) · [Code](https://github.com/mit-han-lab/pear)

## ASPIRE

A coding agent uses execution traces to diagnose failed robot programs, test repairs, and keep validated code as reusable skills. ASPIRE also searches across alternative programs, so a poor initial attempt does not determine the only strategy the agent will explore.

Read the perturbation experiments and held-out long-horizon tasks separately. The first set tests whether repairs help under changing conditions. The second asks whether a skill discovered in one task helps an agent solve a new task. Check the tasks that produced the library and how they differ from those used to evaluate transfer. [arXiv](https://arxiv.org/abs/2607.00272) · [Project](https://research.nvidia.com/labs/gear/aspire/) · [Code](https://github.com/NVlabs/ASPIRE)

## When skill improvements stop compounding

After 123 improvement rounds, the system learned useful capabilities, including active search. It still failed to place objects on the specified shelf in the end-to-end task. The study traces the gap to relation grounding, how early failures restrict experience with later steps, and what the harness checks.

Read the tested skill changes alongside full-task success. Ask which stages the agent actually reaches and what evidence its checks receive. A local pass can measure a real improvement while leaving the hardest part of the task untested. [arXiv](https://arxiv.org/abs/2609.31760)

## RoboVerify

When the learned manipulation policy fails, a tool-using agent proposes several recovery actions. It selects a candidate using geometric evidence computed from observations. The TakeOver-520 benchmark starts at recorded policy failures, and a separate set of experiments tests complete tasks on a physical robot.

Keep the two settings separate when interpreting results. Recovery on a known failed state measures how well the agent chooses an intervention. A full episode also depends on when the system recognizes the failure and how often the base policy needs help. [arXiv](https://arxiv.org/abs/2611.40769) · [Code](https://github.com/yzliu84/RoboVerify) · [Benchmark details](https://github.com/yzliu84/RoboVerify#benchmarks)
