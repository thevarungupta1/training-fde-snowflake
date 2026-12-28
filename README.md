# CBRE | AI Engineering Full Stack

This repository is the learner handbook for the CBRE AI Engineering Full Stack program. You will start with Snowflake architecture and data loading, then move through querying, performance, access control, and developer tools. Later modules cover application engineering, generative AI, data platforms, agents, and production AI applications.

All Snowflake exercises use a fictional commercial property portfolio. Areas are in square feet. Monetary values are in Indian rupees. The records are synthetic and contain no production or personal data.

**Start here** · [How to use this repository](#how-to-use-this-repository) · [Curriculum](#curriculum) · [Snowflake labs](#snowflake-labs) · [Trainer notes](#trainer-notes)

## How to use this repository

1. Open the presentation for the current module, then complete the linked labs in order.
2. For Snowflake work, sign in to Snowsight with your assigned learner role. Confirm your warehouse, database, and private schema before you run SQL.
3. Replace every occurrence of `LEARNER_01` with your assigned schema in each script and notebook file.
4. Keep the tables from Labs 02 and 03 for Lab 05, and keep the `PROPERTIES` table for Lab 09. Recovery scripts are available if you missed a session.
5. Preview Markdown files in VS Code with **Ctrl+Shift+V**, or open them in any Markdown viewer.

Presentations and labs are currently available for Modules 01 and 02. Materials for the remaining modules will be added as they are released.

## Curriculum

The program is organized into five phases and 23 named modules. Each module lists its topic, duration, primary tools, presentation, and labs.

### Phase 1 · Foundations · 14 hours

| Module | Topic | Duration | Main tools | Presentation | Labs |
|---:|---|---:|---|---|---|
| 01 | Snowflake Architecture and Data Loading | 4h | Snowsight, Amazon S3 | [01 · Snowflake Architecture and Data Loading](Presentations/01%20-%20Snowflake-Architecture-and-Data-Loading.pdf) | [Labs 01–04](Labs/README.md#module-01--snowflake-architecture-and-data-loading) |
| 02 | Snowflake Querying, Performance, Cost, Access, and Developer Tools | 4h | Snowsight, Snowpark | [02 · Snowflake Querying, Performance, Cost, Access, and Developer Tools](Presentations/02%20-%20Snowflake-Querying-Performance-Cost-Access-and-Developer-Tools.pdf) | [Labs 05–09](Labs/README.md#module-02--snowflake-querying-performance-cost-access-and-developer-tools) |
| 03 | Working with GitHub Copilot in VS Code | 3h | VS Code, GitHub Copilot, GitHub | Coming soon | Coming soon |
| 04 | Application Basics | 3h | FastAPI, Postgres, pytest | Coming soon | Coming soon |

### Phase 2 · AI building blocks · 16 hours

| Module | Topic | Duration | Main tools | Presentation | Labs |
|---:|---|---:|---|---|---|
| 05 | LLMs and Gemini for Engineers | 4h | Gemini (`google-genai` SDK) | Coming soon | Coming soon |
| 06 | Building RAG Systems | 4h | Gemini embeddings, Postgres with pgvector | Coming soon | Coming soon |
| 07 | Designing AI Systems and Building a Simple Agent by Hand | 4h | Gemini function calling | Coming soon | Coming soon |
| 08 | Memory, State, and Context Optimization | 4h | Gemini, Postgres with pgvector | Coming soon | Coming soon |

### Phase 3 · Data platform · 29.5 hours

| Module | Topic | Duration | Main tools | Presentation | Labs |
|---:|---|---:|---|---|---|
| 09 | From Business Use Case to Data Design; OLTP vs OLAP | 4h | Snowsight, Postgres | Coming soon | Coming soon |
| 10 | Dimensional Modeling for Performance and Cost | 4h | Snowsight | Coming soon | Coming soon |
| 11 | Data Vault in Depth | 6h | Snowsight | Coming soon | Coming soon |
| 12 | Batch and Micro-batch Pipelines | 3.5h | Snowpipe, streams, tasks | Coming soon | Coming soon |
| 13 | Near-real-time Pipelines: Latency vs Cost | 4h | Snowpipe Streaming, dynamic tables | Coming soon | Coming soon |
| 14 | Data Quality Built into Pipelines | 4h | Data metric functions, Cortex AI functions | Coming soon | Coming soon |
| 15 | Governance: Lineage, MDM, Security, Retention | 4h | Snowflake governance features | Coming soon | Coming soon |

### Phase 4 · Semantic layer and agents · 26 hours

| Module | Topic | Duration | Main tools | Presentation | Labs |
|---:|---|---:|---|---|---|
| 16 | Semantic Layers and OLAP Cubes | 4h | Semantic views, Cortex Analyst, Kyvos | Coming soon | Coming soon |
| 17 | Building Agents with ADK | 4h | Google ADK, Postgres | Coming soon | Coming soon |
| 18 | Workflows and Multi-agent Systems | 4h | Google ADK | Coming soon | Coming soon |
| 19 | Tools, MCP, and Skills | 4h | Google ADK, MCP | Coming soon | Coming soon |
| 20 | Chat with Data: Cortex Agent and ADK Agent | 4h | Cortex Agents, Google ADK, FastAPI | Coming soon | Coming soon |
| 21 | Testing and Evaluation | 6h | ADK evaluation, Langfuse | Coming soon | Coming soon |

### Phase 5 · Building the application · 8 hours

| Module | Topic | Duration | Main tools | Presentation | Labs |
|---:|---|---:|---|---|---|
| 22 | Designing AI Applications for Scale | 4h | FastAPI, Locust | Coming soon | Coming soon |
| 23 | Guardrails, Governance, and Application Security | 4h | ADK plugins, FastAPI | Coming soon | Coming soon |

## Snowflake labs

Module 01 covers Snowflake architecture, virtual warehouses, Snowsight, file formats, internal and external stages, bulk loading, and load-error handling.

Module 02 covers joins, aggregation, window functions, JSON processing, partition pruning, caching, Query Profile, warehouse cost, role-based access control, and Snowpark Python.

| Module | Lab | Presentation slide | Minutes |
|---|---|---:|---:|
| 01 | [01 · Create Your Snowflake Environment](Labs/01-create-your-snowflake-environment/README.md) | 15 | 25 |
| 01 | [02 · Load CSV Files Using an Internal Stage](Labs/02-load-csv-files-using-an-internal-stage/README.md) | 20 | 30 |
| 01 | [03 · Load Enterprise Data from Amazon S3](Labs/03-load-enterprise-data-from-amazon-s3/README.md) | 22 | 30 |
| 01 | [04 · Troubleshoot Data Loading Errors](Labs/04-troubleshoot-data-loading-errors/README.md) | 24 | 10 |
| 02 | [05 · Property Portfolio Analytics Using SQL](Labs/05-property-portfolio-analytics-using-sql/README.md) | 8 | 30 |
| 02 | [06 · Process Smart Building Sensor Data](Labs/06-process-smart-building-sensor-data/README.md) | 11 | 12 |
| 02 | [07 · Investigate Query Performance](Labs/07-investigate-query-performance/README.md) | 17 | 20 |
| 02 | [08 · Implement Role Based Access Control](Labs/08-implement-role-based-access-control/README.md) | 23 | 15 |
| 02 | [09 · Transform Property Data with Snowpark](Labs/09-transform-property-data-with-snowpark/README.md) | 26 | 25 |

Lab timings cover learner work only. Module 02, slide 27, is an optional ten-minute challenge inside Lab 09. Each lab folder contains a `README.md` manual. SQL scripts, sample files, expected results, and recovery scripts live in that lab’s `References` folder.

Open the [Snowflake lab index](Labs/README.md) for the recommended sequence, environment conventions, and recovery guidance.

## Trainer notes

Trainer setup, provisioning scripts, and class-day checks are documented in the [Snowflake lab index](Labs/README.md#trainer-checklist). Learners should use only their assigned role and private schema.

## Verification scope

Expected values in the labs come from the included synthetic records. Snowflake operations, Amazon S3 trust, notebook runtime availability, and observed query timings require a live rehearsal in the training account.
