# Evaluating robot-use agents

[Home](../README.md) · [Paper index](../README.md#papers) · [Benchmarks and code](resources.md) · [Workbench](workbench.md)

## Choose a benchmark that isolates your question

| Question | Starting point | What the setup measures |
| --- | --- | --- |
| Does the model benefit from richer tools or observations? | CaP-Bench and the OpenCaP audit | Success at different levels of action abstraction and perception access. [CaP-X](https://arxiv.org/abs/2603.22435) · [OpenCaP](https://arxiv.org/abs/2612.02930) |
| How does the policy handle changes in instruction or scene? | LIBERO-PRO | Robustness under specific task, object, initial-state, and environment changes. [LIBERO-PRO](https://arxiv.org/abs/2510.03827) |
| Can the agent connect what it understands with what it does? | e2RUA and RoboDeliberator | e2RUA pairs probes and execution in a bimanual episode. RoboDeliberator separates individual abilities from coordinated execution. [e2RUA](https://arxiv.org/abs/2612.10501) · [RoboDeliberator](https://arxiv.org/abs/2612.10561) |
| Does memory help across a chain of tasks? | RoboMite or RoboEscape | RoboMite evaluates dependencies across manipulation tasks. RoboEscape tests exploration and mechanism use in single-room and multi-room levels. [RoboMite](https://arxiv.org/abs/2611.37041) · [RoboEscape](https://arxiv.org/abs/2612.02012) |
| Can the agent recover after a policy fails? | TakeOver-520 | Recovery from a recorded failed state. Full-episode experiments answer a separate question about detection and intervention together. [RoboVerify](https://arxiv.org/abs/2611.40769) |
| Can the approach work on hardware? | RoboDojo's physical-robot protocol | Manipulation on real hardware under documented tasks and reset procedures. Read the real and simulation results separately. [RoboDojo](https://arxiv.org/abs/2607.04434) |

## Compare two results

1. Match the benchmark release, task subset, perturbations, seeds, trial count, and success criteria. A score over a task subset answers a narrower question than the full benchmark.
2. Record the model version, what the agent observes, and what commands it can issue. List access to simulator object poses, prewritten skills, generated code, and learned low-level policies.
3. Record the interaction budget and clock. Include retries, model calls, and whether physics pauses during inference. Report end-to-end wall time as well as per-call latency. [Astranomy](https://research.nvidia.com/labs/srl/projects/astranomy/) · [Thinking Faster](https://arxiv.org/abs/2612.06920)
4. Separate what the system learns during the evaluation from what it brings into the episode. Track memory and skill reuse, resets, operator assistance, and failures before task completion. [ASPIRE](https://arxiv.org/abs/2607.00272) · [ENPIRE](https://arxiv.org/abs/2606.19980)

## Record a run

| Field | Record |
| --- | --- |
| Task and conditions | Benchmark version, exact split, simulator or robot, task IDs, seeds |
| Agents and interfaces | Model and version, prompts and tool definitions, observation sources, action interface, policy weights |
| Budget | Trials, retry limits, model calls, elapsed time, inference cost where available, robot time |
| Outcomes | Successes and total attempts, stage progress, timeouts, recovery rate, whether an operator intervened |
| Reproduction | Code revision, configuration files, environment, and where to find logs or videos |

Start a reproduction with the published task subset and reference configuration. Save a small rollout trace to confirm observations, actions, and success checks line up before scaling up. To isolate a change, hold the model, episode set, and tools fixed, then vary the part you want to study. [JustRUA](https://arxiv.org/abs/2611.16009) · [OpenCaP reproduction guide](https://github.com/forall-labs/OpenCaP/blob/main/docs/REPRODUCE.md)
