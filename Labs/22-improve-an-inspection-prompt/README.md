# Lab 22 — Improve an Inspection Prompt

**CBRE · AI Engineering Full Stack** · Module 05 · Slide 17 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will compare four prompt versions against a known report.

## Topic overview

Role, examples, field constraints and evidence rules affect different aspects of a response. Keep the source constant to isolate prompt changes.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the VS Code Jupyter extension and the course Python kernel with Gemini access.

## Business scenario

A summary omitted the elevator issue and guessed a repair budget.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Capture a baseline

Read the report and run a one-line request. Mark any omission or unsupported assertion. Replace the ellipsis on the TODO line with `Path("inspection.txt").read_text()` before running.

### Step 3 — Improve in stages

Read each added clause. Compare role only, a format example, then source restrictions. Check whether both assets remain present.

### Step 4 — Probe the missing value

Ask for the budget with the grounded prompt. Compare with the source and save the best instruction locally.

### Check your work

Verify A1 and A2, both priorities, and no invented cost. Record one reason for each prompt change.

**If you get stuck.** If the table includes lighting as a defect, add an explicit rule to omit passed checks and rerun only the last variant.

## Conclusion

You can now compare four prompt versions against a known report.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [inspection.txt](References/inspection.txt)
- [Further reading](https://ai.google.dev/gemini-api/docs/prompting-strategies)
