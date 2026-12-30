# Lab 28 — Find Equipment IDs with Hybrid Search

**CBRE · AI Engineering Full Stack** · Module 06 · Slide 19 · 25 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will compare semantic, lexical and exact lookup before combining their rankings.

## Topic overview

Full-text search normalizes terms. Asset equality preserves literal identity. Reciprocal rank fusion sums 1/(60 + rank) across lists. The first cell restores missing embeddings if needed.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the course Jupyter kernel and Gemini access. For Labs 26–29 start the Lab 18 database.

## Business scenario

The team must distinguish AHU-B2-047 from 041 and 048. A similar procedure can carry a different service interval.

**Quota check.** On an empty database the first cell can make up to 49 Gemini embedding calls. Check your allowance before starting.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Record the vector baseline

Look for the target in the first three hits. Record its rank even when vector retrieval succeeds.

### Step 3 — Compare literal matches

Inspect lexical in rag.py. Compare the returned pages to the exact asset query. Read the AMBER entry and identify which page contains the interval.

### Step 4 — Fuse and compare

Read the three lists and rank loop in hybrid. Compare the expected page rank before and after fusion. Repeat with 041 and 048 by changing both the question and target values. Replace the ellipsis on the TODO line with `hybrid(conn,v,q,b)` before running.

### Check your work

MAN-002 page 3 specifies 30 days for 047. The other intervals are 15 and 45 days. Report actual rankings, including ties or no improvement.

**If you get stuck.** If vector search already succeeds, use a broad query such as air handling unit maintenance for the vector only, then reintroduce the explicit ID in the exact branch.

## Conclusion

You can now compare semantic, lexical and exact lookup before combining their rankings.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [rag.py](References/rag.py)
- [schema.sql](References/schema.sql)
- [pages.json](References/pages.json)
- [Further reading](https://www.postgresql.org/docs/current/textsearch-controls.html)
