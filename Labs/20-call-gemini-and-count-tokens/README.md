# Lab 20 — Call Gemini and Count Tokens

**CBRE · AI Engineering Full Stack** · Module 05 · Slide 9 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will compare a preflight token count with recorded usage for a maintenance summary.

## Topic overview

Input tokens describe the request. Response metadata separates generated text and thinking where reported. Counting input alone cannot predict the complete charge.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the VS Code Jupyter extension and the course Python kernel with Gemini access.

## Business scenario

A dispatcher needs a one-line ticket summary without an invented fault diagnosis.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Load the complaint

Inspect the text. Underline the asset, location and symptom. Predict whether a root cause can be established.

### Step 3 — Count before calling

Pass the same model and prompt you will use for generation. Record total_tokens.

### Step 4 — Read the response

Execute once. Compare the input count and usage metadata. Add a request for a three-item checklist, then rerun the count and generation cells. Record changes. Replace the ellipsis on the TODO line with `ask(prompt)` before running.

### Check your work

The summary identifies HVAC-101 and floor 3. Reject a claim that a specific part failed.

**If you get stuck.** For missing configuration check variable names without printing the key. For a quota error pause and consult the trainer before retrying.

## Conclusion

You can now compare a preflight token count with recorded usage for a maintenance summary.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [complaint.txt](References/complaint.txt)
- [Further reading](https://ai.google.dev/gemini-api/docs/tokens)
