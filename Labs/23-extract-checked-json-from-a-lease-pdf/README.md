# Lab 23 — Extract Checked JSON from a Lease PDF

**CBRE · AI Engineering Full Stack** · Module 05 · Slide 20 · 25 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will extract five fields from a PDF, validate types and compare each value with the source.

## Topic overview

A schema controls the response shape. A valid date can still be the wrong date. Separate field checks from evidence checks.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the VS Code Jupyter extension and the course Python kernel with Gemini access.

## Business scenario

A property manager needs an expiry date and monthly rent for L-1001.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Inspect the source

Open L-1001.pdf and write down rent, expiry and notice period before submitting it. Inspect the nullable Lease schema in the first cell.

### Step 3 — Extract and validate

Trace Part.from_bytes, response_schema and model_validate_json in extract. Call it once, then inspect all fields. Replace the ellipsis on the TODO line with `extract(path)` before running.

### Step 4 — Compare and save

Compare each field against the answer key and PDF. Save only after the assertion succeeds. Change the expected rent in memory to test the mismatch check.

### Check your work

Verify ₹250,000 per month, 90 days and 31 March 2028.

**If you get stuck.** If validation fails inspect the PDF, the field name and date format. Preserve missing values as null.

## Conclusion

You can now extract five fields from a PDF, validate types and compare each value with the source.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [L-1001.pdf](References/L-1001.pdf)
- [expected.json](References/expected.json)
- [Further reading](https://ai.google.dev/gemini-api/docs/structured-output)
