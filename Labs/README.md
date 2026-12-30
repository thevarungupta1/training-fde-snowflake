# Lab index

Labs 01–29 support Modules 01–06 of the CBRE AI Engineering Full Stack program. Complete them in order. Each lab folder contains a learner manual (`README.md`). Scripts, sample files, expected results, and recovery files are stored in the lab’s `References` folder.

All examples use a fictional property portfolio. Areas are in square feet. Rent and invoice amounts are in Indian rupees. No real CBRE records are included.

Return to the [program handbook](../README.md).

## Before you start with Snowflake

1. Extract the complete lab package and keep the numbered folders together.
2. Sign in to Snowsight with your assigned learner role. Use only your sandbox.
3. The manuals use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace every occurrence of `LEARNER_01` with your assigned schema before you run a script.
4. In Snowsight, open **Projects → Workspaces → My Workspace**. Create a SQL file, paste one statement block at a time, and run the selected statement with **Ctrl+Enter** (Windows) or **Cmd+Enter** (Mac). Do not run an entire SQL file at once.
5. Keep the tables from Labs 02 and 03 for Lab 05, and keep `PROPERTIES` for Lab 09. If a required table is missing, use the recovery script named in that lab.

## Module 01 · Snowflake Architecture and Data Loading

Presentation: [01 · Snowflake Architecture and Data Loading](../Presentations/01%20-%20Snowflake-Architecture-and-Data-Loading.pdf)

This module introduces Snowflake storage, compute, and cloud services. You will create a working environment, load CSV files from an internal stage, load related extracts from Amazon S3, and diagnose conversion errors.

| Lab | Slide | Minutes |
|---|---:|---:|
| [01 · Create Your Snowflake Environment](01-create-your-snowflake-environment/README.md) | 15 | 25 |
| [02 · Load CSV Files Using an Internal Stage](02-load-csv-files-using-an-internal-stage/README.md) | 20 | 30 |
| [03 · Load Enterprise Data from Amazon S3](03-load-enterprise-data-from-amazon-s3/README.md) | 22 | 30 |
| [04 · Troubleshoot Data Loading Errors](04-troubleshoot-data-loading-errors/README.md) | 24 | 10 |

## Module 02 · Snowflake Querying, Performance, Cost, Access, and Developer Tools

Presentation: [02 · Snowflake Querying, Performance, Cost, Access, and Developer Tools](../Presentations/02%20-%20Snowflake-Querying-Performance-Cost-Access-and-Developer-Tools.pdf)

This module uses the loaded portfolio to answer business questions, inspect query work, apply role-based access, and publish a Snowpark summary.

| Lab | Slide | Minutes |
|---|---:|---:|
| [05 · Property Portfolio Analytics Using SQL](05-property-portfolio-analytics-using-sql/README.md) | 8 | 30 |
| [06 · Process Smart Building Sensor Data](06-process-smart-building-sensor-data/README.md) | 11 | 12 |
| [07 · Investigate Query Performance](07-investigate-query-performance/README.md) | 17 | 20 |
| [08 · Implement Role Based Access Control](08-implement-role-based-access-control/README.md) | 23 | 15 |
| [09 · Transform Property Data with Snowpark](09-transform-property-data-with-snowpark/README.md) | 26 | 25 |

Lab timings cover learner work only. Module 02, slide 27, is an optional ten-minute challenge inside Lab 09. Follow each manual in order, including file uploads and expected failures. The SQL files in `References` mirror the manuals.

## Application and AI setup

Use a personal course copy that includes Labs 10–29. Open the repository root in VS Code. Use one isolated workspace per learner. All examples are fictional. Use **only** the supplied synthetic records with model APIs.

1. Install Python 3.11 or 3.12, Git and the VS Code Python and Jupyter extensions. Sign in to Copilot for Module 03. Confirm your own repository is the push target. Check that agent tools and Copilot review are enabled.
2. From the root run `python -m venv .venv`. Activate with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS/Linux. Run `python -m pip install -r Labs/10-complete-and-test-work-order-calculations/References/requirements.txt`. Select the same interpreter and notebook kernel. [Dependency list](10-complete-and-test-work-order-calculations/References/requirements.txt).
3. Set environment values privately in your workspace before starting VS Code. For local work a root `.env` is also supported by the Python examples. Copy the variable names below and replace placeholders locally. Verify `git check-ignore .env` before saving any key. Never include keys in prompts, notebook output, commits or PRs.
4. For Lab 18 use a unique alphanumeric LAB_PASSWORD in the **terminal environment** or run Compose from its References directory with `docker compose --env-file ../../../.env up -d`. With a root .env use that same --env-file option for **every** Compose command. Pre-pull pgvector/pgvector:pg16. Keep the same database through Lab 29. Stop it afterwards with `docker compose stop` in Lab 18. Do not delete the volume between sessions.
5. For Modules 05–06 choose generation IDs available in the assigned account. GEMINI_MODEL is the default Flash ID. Confirm access to gemini-embedding-2 for Module 06. Open each lab notebook with a fresh kernel in its References directory. Use the starter and fill TODOs. Restart the kernel before opening a solution so similarly named helpers are reloaded.
6. A late joiner can start Lab 18's database, then run any of Labs 26–29. Each uses the same small corpus and skips unchanged rows. New embeddings and generation use quota. Compare prices with the [current rate card](https://ai.google.dev/gemini-api/docs/pricing). The sample rates are arithmetic examples only.

```dotenv
LAB_PASSWORD=replace_with_unique_local_value
GEMINI_API_KEY=replace_locally
GEMINI_MODEL=your_flash_id
GEMINI_MODEL_PRO=your_pro_id
GEMINI_MODEL_FLASH=your_flash_id
GEMINI_MODEL_LITE=your_flash_lite_id
```

Slide numbers below refer to the planned teaching sequence. Follow the lab title if an exported slide number differs.

## Module 03 · Working with GitHub Copilot in VS Code

Presentation: [Working with GitHub Copilot in VS Code](../Presentations/03%20-%20GitHub-Copilot-in-VS-Code-See-It-in-Action.pdf)

| Lab | Slide | Minutes |
|---|---:|---:|
| [10 · Complete and Test Work Order Calculations](10-complete-and-test-work-order-calculations/README.md) | 9 | 20 |
| [11 · Implement Priorities with Copilot Agent](11-implement-priorities-with-copilot-agent/README.md) | 13 | 20 |
| [12 · Configure Repository Instructions](12-configure-repository-instructions/README.md) | 16 | 15 |
| [13 · Create a Reusable Endpoint Prompt and Reviewer](13-create-a-reusable-endpoint-prompt-and-reviewer/README.md) | 19 | 15 |
| [14 · Submit a Pull Request for Copilot Review](14-submit-a-pull-request-for-copilot-review/README.md) | 22 | 20 |

## Module 04 · Application Basics

Presentation: [Application Basics](../Presentations/04%20-%20Module-4-From-Request-to-Database-the-Work-Order-API.pdf)

| Lab | Slide | Minutes |
|---|---:|---:|
| [15 · Start a FastAPI Service](15-start-a-fastapi-service/README.md) | 7 | 15 |
| [16 · Build the Work Order REST API](16-build-the-work-order-rest-api/README.md) | 11 | 20 |
| [17 · Compare Sequential and Concurrent HTTP Calls](17-compare-sequential-and-concurrent-http-calls/README.md) | 15 | 20 |
| [18 · Persist Work Orders in PostgreSQL](18-persist-work-orders-in-postgresql/README.md) | 19 | 30 |
| [19 · Test the Work Order API with pytest](19-test-the-work-order-api-with-pytest/README.md) | 22 | 15 |

## Module 05 · LLMs and Gemini for Engineers

Presentation: [LLMs and Gemini for Engineers](../Presentations/05%20-%20Gemini-at-Work-in-Real-Estate.pdf)

| Lab | Slide | Minutes |
|---|---:|---:|
| [20 · Call Gemini and Count Tokens](20-call-gemini-and-count-tokens/README.md) | 9 | 20 |
| [21 · Benchmark Gemini on an Inspection Report](21-benchmark-gemini-on-an-inspection-report/README.md) | 13 | 25 |
| [22 · Improve an Inspection Prompt](22-improve-an-inspection-prompt/README.md) | 17 | 20 |
| [23 · Extract Checked JSON from a Lease PDF](23-extract-checked-json-from-a-lease-pdf/README.md) | 20 | 25 |
| [24 · Build a Lease Review Assistant](24-build-a-lease-review-assistant/README.md) | 23 | 25 |

## Module 06 · Building RAG Systems

Presentation: [Building RAG Systems](../Presentations/06%20-%20Retrieval-Augmented-Generation-for-Facilities.pdf)

| Lab | Slide | Minutes |
|---|---:|---:|
| [25 · Compare Answers with and without Evidence](25-compare-answers-with-and-without-evidence/README.md) | 6 | 15 |
| [26 · Chunk and Embed Facilities Documents](26-chunk-and-embed-facilities-documents/README.md) | 12 | 30 |
| [27 · Filter Semantic Search by Building](27-filter-semantic-search-by-building/README.md) | 16 | 20 |
| [28 · Find Equipment IDs with Hybrid Search](28-find-equipment-ids-with-hybrid-search/README.md) | 19 | 25 |
| [29 · Build and Evaluate a Facilities RAG Assistant](29-build-and-evaluate-a-facilities-rag-assistant/README.md) | 22 | 30 |

## Trainer checklist

**Modules 03–06.** Rehearse in a learner account. Verify permissions, model availability, per-learner quotas, database isolation and notebook paths. Use the completed notebooks to recover. Live outputs and timings vary.

**Snowflake**

1. Use a disposable Snowflake training account with a warehouse budget and an assigned login for each learner. Have an authorized administrator adapt [provision.sql](provision.sql) before class. Replace `CBRE_L01`, `LEARNER_01`, and `TRAINING_USER` for each learner. Do not give learners administrator roles. The default is a precreated isolated schema.
2. Test stage uploads and S3 reads using Lab 03’s [trainer setup guide](03-load-enterprise-data-from-amazon-s3/References/trainer-setup.md). The internal fallback uses the same three files. Lab 04 uses a separate 100-row batch. For Lab 05, reuse Labs 02–03 or restore in an empty schema. Recovery files contain many statements. Run them only when needed, in chunks at statement boundaries if necessary.
3. For Lab 07, build the shared 10-million-row transient table once using [prepare.sql](07-investigate-query-performance/References/prepare.sql) with `SHARED` selected. Confirm schema `USAGE`, table `SELECT`, and the ability to inspect the learner’s own Query Profile. The build and queries consume credits. Do not promise a specific runtime.
4. For Lab 08, have the sandbox administrator run [trainer.sql](08-implement-role-based-access-control/References/trainer.sql), assign both test roles, and confirm the denial using an ordinary learner login. For Lab 09, prepare an approved notebook service, test `get_active_session`, and verify learner write access. Budget for compute and notebook services.
5. Rehearse with one learner account before the batch. No production data, cloud credentials, or personal information are needed. The source model links `PAYMENTS` → `LEASES` → `TENANTS` and `PROPERTIES`. Maintenance data is outside these nine exercises.
6. After review, revoke temporary role assignments and stop dedicated class compute. Inventory learner schemas, shared objects, and the S3 prefix before removing only approved training resources. No automatic account cleanup runs.

## Verification scope

Expected values come from the included synthetic records. Snowflake-specific operations, AWS trust, runtime availability, and observed timings require a live rehearsal.
