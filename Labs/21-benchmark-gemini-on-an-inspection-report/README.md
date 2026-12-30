# Lab 21 — Benchmark Gemini on an Inspection Report

**CBRE · AI Engineering Full Stack** · Module 05 · Slide 13 · 25 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will compare quality, latency and estimated token charges across three configured model IDs.

## Topic overview

Control the report and prompt. A single call is a sample. Repeat within the class quota before drawing performance conclusions.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the VS Code Jupyter extension and the course Python kernel with Gemini access.

## Business scenario

Operations needs the least expensive model that preserves both defect descriptions and recommended actions.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Confirm the benchmark

Read inspection.txt. Check the three model IDs with the trainer. Replace the illustrative USD per million input and output rates with approved rates if available.

### Step 3 — Run a controlled comparison

Run one call per model. Inspect any returned thinking counts. Keep the prompt unchanged. If supported, try a second run with a different thinking level using the optional example in thinking.txt. Replace the ellipsis on the TODO line with `usage(r)` before running.

### Step 4 — Choose a model

Score each response from 0 to 2 for assets, defects, complete actions, absence of unsupported details and requested format. Enter the three sums in execution order. Compare projected costs for 10,000 similar reports.

### Check your work

Explain your choice using at least one missing or preserved detail, recorded seconds and a cost assumption.

**If you get stuck.** Check access to each configured model. If one is unavailable record the gap and remove that tier from the models dictionary before the loop.

## Conclusion

You can now compare quality, latency and estimated token charges across three configured model IDs.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [inspection.txt](References/inspection.txt)
- [illustrative-rates.json](References/illustrative-rates.json)
- [thinking.txt](References/thinking.txt)
- [Further reading](https://ai.google.dev/gemini-api/docs/pricing)
