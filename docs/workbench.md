# Workbench

[Home](../README.md) · [Benchmarks and code](resources.md) · [Evaluation guide](evaluation.md)

Follow a single episode before comparing systems. Start in your browser or inspect the published results. When you move to a simulator, keep the first run small enough to watch from start to finish.

## Watch the policy make a decision

Open the Push-T tutorial and go to **How Do Agentic Policies Work?** Read the Tools and Runtime sections together. In the reference script, `observe()` reports position and angle error. The model can choose whether to push or rotate the block, and `complete()` checks that both errors are within tolerance. That gives you one loop you can audit from input to outcome. [Browser tutorial](https://agenticpolicies.org/tutorial/) · [Reference script](https://github.com/VT-Collab/agentic-tutorial/blob/main/agentic_policy.py)

1. Pick one decision. Write down the position and angle errors the model sees.
2. Follow the selected tool into the code. Check which movement the tool handles and which part the model chooses.
3. Read the next observation. Ask whether the move improved both errors and whether the episode can stop.

The upstream README explains how to run the example locally. It prints the model's decisions and saves a GIF for replay. [Run Push-T locally](https://github.com/VT-Collab/agentic-tutorial#agentic-policies)

## Inspect a failure

In OpenCaP's released retry-loop results, two models each failed 30 spill-wiping scenes. Gemma 3 4B raised an error in all 30. Qwen3 0.6B raised an error in none. A success table gives both the same score. An agent waiting for an exception gets very different evidence from the two runs. [Released results](https://github.com/forall-labs/OpenCaP/blob/main/paper/figures/data/silent_m1.json)

Compare the `failed_scenes`, `raised_scenes`, and `time_limit_scenes` fields for another task. Write one sentence about which failures the retry loop could detect from its logs. Then look at the authors' instructions for reproducing the audit from released data. [Reproduction guide](https://github.com/forall-labs/OpenCaP/blob/main/docs/REPRODUCE.md)

## Move to a longer task

RoboEscape provides a reference controller, released levels, and recorded evaluation attempts. Start with the authors' quick start for a single **Basic** level. The Linux and Isaac Sim setup needs an NVIDIA GPU. Reviewing the released attempts is another way to study the tasks. [Simulator quick start](https://github.com/FudanCVL/RoboEscape#quick-start) · [Released levels and attempts](https://huggingface.co/FudanCVL/RoboEscape)

Pair the reference run's plan-step JSON with its video. Mark the first step that changes what the robot can do next, such as opening a path into another room. In an agent run, record the last step that actually succeeded and the tool calls that followed. This gives you a failure description you can compare across runs. [Evaluation protocol](https://github.com/FudanCVL/RoboEscape#evaluation) · [Run record](evaluation.md#record-a-run)
