# Blogs and technical reports

[Home](../README.md) · [Foundations and selected papers](classics.md)

## Robot-use agents

*Phillip Isola · 2026-09-07 · Essay*

Isola draws an analogy to computer-use agents. A general-purpose model can observe a robot through sensor interfaces and act on the world through control interfaces. The essay raises a question worth carrying into OpenRUA and direct pose prediction papers. Which decisions can a general-purpose model handle given the timing, deployment, and reliability requirements of a robot? [Original essay](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html)

## Robots That Write Their Own Code

*Google Research · 2022-11-02 · Technical blog*

Short manipulation examples show how Code as Policies turns language instructions into Python programs. Look at the API calls, geometry, and branches to see where a policy can fail and which capabilities come from the robot software. [Original post](https://research.google/blog/robots-that-write-their-own-code/) · [Paper notes](classics.md#code-as-policies)

## Claude plays robotics

*Anthropic · 2026-07-09 · Research blog*

The team compares direct control, controller generation, supervision of pretrained policies, and assistance with training across manipulation, quadruped, and humanoid tasks. Read the plots by robot and control interface. The Go2 experiments use a physical robot, while some simulations can pause during inference. That difference matters when judging action timing. [Original post](https://www.anthropic.com/research/claude-plays-robotics)

## What Is a Robot-Use Agent

*Zhaoyang Chu · 2026-10-01 · Technical blog*

The post describes OpenRUA in terms of ROS 2 topics, services, actions, and file operations. Follow one interaction to see how the model reads observations, measures a spatial relation, and uses feedback in a control program. The paper's simulation setup shows what the native ROS 2 stack supplies to the model. [Original post](https://openrua.sh/blog/what-is-a-robot-use-agent) · [Paper notes](classics.md#openrua)

## Astranomy

*NVIDIA Seattle Robotics Lab · 2026-10-14 · Technical report*

The team tests one base model in three roles. It generates actions directly, acts with a persistent context, or supervises a separate robot policy. On RoboLab-120, compare the success rate, per-call latency, and API cost per successful episode to see what each role costs in time and money. [Original report](https://research.nvidia.com/labs/srl/projects/astranomy/)

## Accelerating Robot-Use Agents

*Agent as Policy team · Engineering write-up*

The authors use batched execution, reusable measurement tools, and cached scene state to reduce time spent waiting for the model. The timing breakdown distinguishes model response time from total task time. Batching steps can shorten a run and also change when the agent gets a fresh observation. [Original post](https://jill0001.github.io/blog/accelerating-robot-use-agents/) · [Agent as Policy notes](classics.md#agent-as-policy)

## Thinking Faster

*By Crux team · 2026-12 · Project write-up*

The project page shows simulated bicycle rides with model-generated joint targets, generated controllers, and a trained policy. Check the control clock beside each result. Pausing the simulator between decisions changes what the experiment measures, particularly when a rider needs to react before it loses balance. [Project write-up](https://by-crux.github.io/thinking-faster/) · [Code and results](https://github.com/By-Crux/thinking-faster)

## OpenCaP

*Sajjad Pakdamansavoji · 2026-12 · Benchmark audit*

The write-up pairs failed policies with small repairs and records which conditions make the repairs work. Inspect a failure with a program that runs to completion. It shows how a success score can miss information that matters when an agent must decide whether to retry. [Technical write-up](https://github.com/forall-labs/OpenCaP/blob/main/docs/WRITEUP.md)
