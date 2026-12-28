# Snowflake lab index

These nine labs support Modules 01 and 02 of the CBRE AI Engineering Full Stack program. Complete them in order. Each lab folder contains a learner manual (`README.md`). Scripts, sample files, expected results, and recovery files are stored in the lab’s `References` folder.

All examples use a fictional property portfolio. Areas are in square feet. Rent and invoice amounts are in Indian rupees. No real CBRE records are included.

Return to the [program handbook](../README.md).

## Before you start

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

## Trainer checklist

1. Use a disposable Snowflake training account with a warehouse budget and an assigned login for each learner. Have an authorized administrator adapt [provision.sql](provision.sql) before class. Replace `CBRE_L01`, `LEARNER_01`, and `TRAINING_USER` for each learner. Do not give learners administrator roles. The default is a precreated isolated schema.
2. Test stage uploads and S3 reads using Lab 03’s [trainer setup guide](03-load-enterprise-data-from-amazon-s3/References/trainer-setup.md). The internal fallback uses the same three files. Lab 04 uses a separate 100-row batch. For Lab 05, reuse Labs 02–03 or restore in an empty schema. Recovery files contain many statements. Run them only when needed, in chunks at statement boundaries if necessary.
3. For Lab 07, build the shared 10-million-row transient table once using [prepare.sql](07-investigate-query-performance/References/prepare.sql) with `SHARED` selected. Confirm schema `USAGE`, table `SELECT`, and the ability to inspect the learner’s own Query Profile. The build and queries consume credits. Do not promise a specific runtime.
4. For Lab 08, have the sandbox administrator run [trainer.sql](08-implement-role-based-access-control/References/trainer.sql), assign both test roles, and confirm the denial using an ordinary learner login. For Lab 09, prepare an approved notebook service, test `get_active_session`, and verify learner write access. Budget for compute and notebook services.
5. Rehearse with one learner account before the batch. No production data, cloud credentials, or personal information are needed. The source model links `PAYMENTS` → `LEASES` → `TENANTS` and `PROPERTIES`. Maintenance data is outside these nine exercises.
6. After review, revoke temporary role assignments and stop dedicated class compute. Inventory learner schemas, shared objects, and the S3 prefix before removing only approved training resources. No automatic account cleanup runs.

## Verification scope

Expected values come from the included synthetic records. Snowflake-specific operations, AWS trust, runtime availability, and observed timings require a live rehearsal.
