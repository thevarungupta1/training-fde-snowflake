# Lab 29 — Build and Evaluate a Facilities RAG Assistant

**CBRE · AI Engineering Full Stack** · Module 06 · Slide 22 · 30 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will combine filtered hybrid search, reranking and evidence checks into a reusable answer function.

## Topic overview

The reranker prioritizes a named asset then overlapping terms. The assistant accepts only retrieved IDs with matching quotes. A reviewer must still check that the quote supports the claim. Missing Lab 26 rows are rebuilt on startup.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the course Jupyter kernel and Gemini access. For Labs 26–29 start the Lab 18 database.

## Business scenario

A manager wants an answer, its page reference and a clear indication when evidence is missing.

**Quota check.** On an empty database the first cell can make up to 49 Gemini embedding calls. Check your allowance before starting.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Inspect the candidates

Read hybrid and rerank in rag.py. Compare source IDs before and after reranking. Verify the selected records belong to the requested building. Replace the ellipsis on the TODO line with `rerank(rows,q)[:3]` before running.

### Step 3 — Generate with sources

Trace the prompt, validation and fallback in assistant.py. Run an answerable case, a two-source case and a missing price. Compare each quote to the matching page in pages.json. Record unsupported claims even if the quote matches.

### Step 4 — Measure retrieval

Run the small subset first. Use the full list within quota. For answerable cases calculate hit rate, recall, precision and reciprocal rank. Evaluate missing information separately. Record one failed question and a proposed fix.

### Check your work

Check the leak citation against INS-001 page 1. The price question should yield insufficient evidence. The two-source answer needs both the symptom and vendor. Save failures for Module 21.

**If you get stuck.** If a result is insufficient inspect the candidate IDs and literal quotes before changing the prompt. Reopen the connection by restarting the notebook.

## Conclusion

You can now combine filtered hybrid search, reranking and evidence checks into a reusable answer function.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [rag.py](References/rag.py)
- [schema.sql](References/schema.sql)
- [pages.json](References/pages.json)
- [assistant.py](References/assistant.py)
- [evaluation.json](References/evaluation.json)
- [Further reading](https://github.com/pgvector/pgvector)
