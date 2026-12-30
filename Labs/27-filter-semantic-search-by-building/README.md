# Lab 27 — Filter Semantic Search by Building

**CBRE · AI Engineering Full Stack** · Module 06 · Slide 16 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will compare the same vector query across an entire synthetic portfolio and one authorized building.

## Topic overview

Cosine distance orders passages by meaning. HNSW is approximate. Filtering can leave too few matches. An exact scan is a useful reference on small sets. The first cell restores missing Lab 26 data using Gemini.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the course Jupyter kernel and Gemini access. For Labs 26–29 start the Lab 18 database.

## Business scenario

Similar faults occur in three buildings. A dispatcher assigned to Building A must see only its evidence.

**Quota check.** On an empty database the first cell can make up to 49 Gemini embedding calls. Check your allowance before starting.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Embed once

Use the question answering prefix and the same model and size as Lab 26. Compare five results with and without a building scope. Inspect id, building and score. Replace the ellipsis on the TODO line with `semantic(conn,v,b)` before running.

### Step 3 — Check the eligible count

Request five Building C sections. Read the count before changing search settings. Contrast with the number of fixed passages. Replace the ellipsis on the TODO line with `semantic(conn,v,b)` before running.

### Step 4 — Compare with an exact scan

Temporarily disable index scans within one transaction. Compare IDs to the previous query. Inspect the normal plan. If approximate search underfills despite enough rows, try increasing hnsw.ef_search inside a transaction. Keep the building filter. Replace the ellipsis on the TODO line with `semantic(conn,v,b)` before running.

### Check your work

Building C has two sections. Five results are impossible at that scope. Building A has six eligible sections. A sequential plan is reasonable on this tiny dataset.

**If you get stuck.** If connection closed, rerun setup. If counts differ check strategy and rerun Lab 26. Never relax authorization to fill a result list.

## Conclusion

You can now compare the same vector query across an entire synthetic portfolio and one authorized building.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [rag.py](References/rag.py)
- [schema.sql](References/schema.sql)
- [pages.json](References/pages.json)
- [Further reading](https://github.com/pgvector/pgvector)
