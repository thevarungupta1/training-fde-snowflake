# Lab 26 — Chunk and Embed Facilities Documents

**CBRE · AI Engineering Full Stack** · Module 06 · Slide 12 · 30 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

You will compare fixed character windows with page sections and store both in pgvector.

## Topic overview

Every source page is one equipment section. Fixed windows use 120 characters and stride 100, giving 20 characters of overlap. A 768-element float32 vector needs about 3 KB before index overhead. Each new passage incurs embedding usage.

## Prerequisites

- [Complete the Module 03–06 setup](../README.md#application-and-ai-setup).
- Use the course Jupyter kernel and Gemini access. For Labs 26–29 start the Lab 18 database.

## Business scenario

Facilities teams need searchable manuals without losing the equipment ID or page number.

## Detailed steps

### Step 1 — Open the exercise

Open [lab.ipynb](References/lab.ipynb) and choose **Select Kernel → Python Environments**. Use the environment from setup. Run the first cell with **Shift+Enter**. Check the working directory ends in this lab’s `References` folder. Run each remaining cell only when you reach its step. The [completed notebook](References/solution.ipynb) is a recovery copy.

### Step 2 — Extract the pages

Open INS-001.pdf. Inspect page 1 and its matching entry in pages.json. Extract all pages and verify the text. The JSON copy also supplies stable building and asset identifiers.

### Step 3 — Compare the strategies

Inspect split in rag.py. Group by strategy. Compare the first fixed window with the complete section. Identify a sentence broken at character 120. Predict how changing the stride affects calls. Replace the ellipsis on the TODO line with `list(split(records))` before running.

### Step 4 — Embed and store

Read schema.sql and ingest. Identify the title and text prefix, output size, unique ID and indexes. Run once. This makes one paid request per new chunk. Compare counts with the previous cell.

### Check your work

Confirm 14 section records, more fixed windows, and 768 dimensions. Explain how the page number survives chunking.

**If you get stuck.** Start Lab 18 Compose and check LAB_PASSWORD. Rerun from the first cell after quota recovery. Already committed unchanged passages are skipped.

## Conclusion

You can now compare fixed character windows with page sections and store both in pgvector.

## Reference links

- [lab.ipynb](References/lab.ipynb)
- [solution.ipynb](References/solution.ipynb)
- [rag.py](References/rag.py)
- [schema.sql](References/schema.sql)
- [pages.json](References/pages.json)
- [INS-001.pdf](References/INS-001.pdf)
- [MAN-001.pdf](References/MAN-001.pdf)
- [INS-002.pdf](References/INS-002.pdf)
- [MAN-002.pdf](References/MAN-002.pdf)
- [INS-003.pdf](References/INS-003.pdf)
- [Further reading](https://ai.google.dev/gemini-api/docs/embeddings)
