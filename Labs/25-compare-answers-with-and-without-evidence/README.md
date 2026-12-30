# Lab 25 — Compare Answers with and without Evidence

**CBRE · AI Engineering Full Stack** · Module 06 · Slide 6 · 15 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will distinguish a plausible diagnosis from one supported by the inspection.

## Topic overview

Long context works for a known short report. Retrieval selects passages when many buildings and documents compete for context.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the course Jupyter kernel and Gemini access. For Labs 26–29 start the Lab 18 database.

## Business scenario

The duty manager wants to know what caused the cooling failure in Building A.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Ask without evidence

Run the question alone. Save the exact response and mark guesses or uncertainty.

### Step 3 — Add the report

Read inspection.txt. Send a fresh request with the same question, instructions and report. Ask for the section ID and a short quotation. Replace the ellipsis on the TODO line with `usage(r)` before running.

### Step 4 — Check the boundary

Ask who completed the repair. Decide whether the report proves that it happened. Record what a retrieval system would have to locate for this question.

### Check your work

The report confirms a refrigerant leak in A1. Completion and technician identity are undocumented.

**If you get stuck.** If both answers mention the leak, compare their evidence. A correct guess is insufficient for a source-backed answer.

## Conclusion

You can now distinguish a plausible diagnosis from one supported by the inspection.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [inspection.txt](References/inspection.txt)
- [Further reading](https://ai.google.dev/gemini-api/docs/long-context)
