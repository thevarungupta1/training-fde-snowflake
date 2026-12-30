# Lab 24 — Build a Lease Review Assistant

**CBRE · AI Engineering Full Stack** · Module 05 · Slide 23 · 25 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will classify five leases and estimate a 10,000-document processing run.

## Topic overview

Use Gemini to extract facts and Python for reproducible date arithmetic. The estimate assumes one request per lease and excludes retries, caching and storage.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the VS Code Jupyter extension and the course Python kernel with Gemini access.

## Business scenario

The portfolio manager needs renewals in the next 90 days as of 31 December 2026.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Define the rules

Read classify. Missing fields and invalid rent require review. Negative remaining days mean expired. Predict classifications for zero, 90 and 91 days.

### Step 3 — Process five PDFs

Run this cell once. Compare each row to expected.json and investigate differences before using the output. Save the report locally. Replace the ellipsis on the TODO line with `classify(lease)` before running.

### Step 4 — Project cost

Set tier to match the model in use and check illustrative-rates.json. Multiply average input and billable output by their respective rates per million. Explain when repeated policy text might justify caching and why unique PDFs still cost tokens.

### Check your work

In ID order expect Active, Renewal due, Missing or invalid, Active and Expired. Check verified before accepting a row.

**If you get stuck.** For an offline rules check, instantiate Lease(**key) for each answer key. Token costs require measured usage.

## Conclusion

You can now classify five leases and estimate a 10,000-document processing run.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [L-1001.pdf](References/L-1001.pdf)
- [L-1002.pdf](References/L-1002.pdf)
- [L-1003.pdf](References/L-1003.pdf)
- [L-1004.pdf](References/L-1004.pdf)
- [L-1005.pdf](References/L-1005.pdf)
- [expected.json](References/expected.json)
- [illustrative-rates.json](References/illustrative-rates.json)
- [Further reading](https://ai.google.dev/gemini-api/docs/)
