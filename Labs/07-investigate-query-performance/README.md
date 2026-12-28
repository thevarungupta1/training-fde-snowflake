# Lab 07 — Investigate Query Performance

**CBRE · AI Engineering Full Stack** · Module 02 · Slide 17 · 20 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will compare a full-year payment total with a March total, inspect Query Profile scan evidence, and then observe persisted result reuse. You will record the partitions and bytes Snowflake scanned, together with elapsed time.

## Topic overview

Snowflake stores table data in **micro-partitions**. A selective date filter can skip partitions that cannot contain matching rows. That behavior is **partition pruning**. After data is read, a warehouse can keep recently used data in its local cache.

A separate feature, **persisted query results**, can return a previous result without scanning the table again when the same query is repeated and the underlying data has not changed. Elapsed time alone does not distinguish pruning, warehouse cache, and result reuse. Query Profile shows partitions scanned, bytes scanned, and whether a scan operator ran.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema in all files before running them.
- Use a dedicated fresh SQL session.
- Ask the trainer to confirm that the shared table exists, or allow a one-time local build with [References/prepare.sql](References/prepare.sql). A build consumes compute.
- Keep [References/observations.csv](References/observations.csv) open so you can record Query Profile metrics.
- The matching SQL script is [References/lab.sql](References/lab.sql).

## Business scenario

An analyst wants one month of payment totals. You will compare the work performed for the full year and for March. The two ranges intentionally answer different questions. Your job is to explain the scan difference. Elapsed time can vary with warehouse state.

## Detailed steps

Open **Projects → Workspaces → My Workspace**. Select **+ → SQL File**. Paste one SQL block at a time, or copy [References/lab.sql](References/lab.sql) into the editor. Select the intended statement and press **Ctrl+Enter** (Windows) or **Cmd+Enter** (Mac). Keep the same SQL session. **Do not run the whole file at once.** Some steps require actions outside the editor.

### Step 1 — Check your working context

Run the following statements in order. Confirm your assigned role, warehouse, database, and schema in the result before continuing. If any value is wrong, stop and correct the selection.

```sql
USE WAREHOUSE TRAINING_WH;
USE DATABASE CBRE_TRAINING_DB;
USE SCHEMA LEARNER_01;
SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();
```

### Step 2 — Select one dataset

Use the shared table by default. For a private build, run [References/prepare.sql](References/prepare.sql) first and change `SHARED` to your assigned schema in the `SET` statement. Save the original parameter value from the `SHOW` result.

```sql
SET LAB_SOURCE = 'CBRE_TRAINING_DB.SHARED.L07_PAYMENTS';
SHOW PARAMETERS LIKE 'USE_CACHED_RESULT' IN SESSION;
SELECT COUNT(*), MIN(PAYMENT_DATE), MAX(PAYMENT_DATE) FROM IDENTIFIER($LAB_SOURCE);
```

Expect **10,000,000** rows spanning **1 January to 31 December 2026**. Keep the same warehouse throughout.

### Step 3 — Run A and B separately

Disable persisted result reuse for this session. Run A for the year, then B for March. Save each query ID.

```sql
ALTER SESSION SET USE_CACHED_RESULT=FALSE;
-- A
SELECT SUM(AMOUNT) AS TOTAL_INR, COUNT(*) AS INVOICES
FROM IDENTIFIER($LAB_SOURCE);
-- B
SELECT SUM(AMOUNT) AS TOTAL_INR, COUNT(*) AS INVOICES
FROM IDENTIFIER($LAB_SOURCE)
WHERE PAYMENT_DATE >= '2026-03-01' AND PAYMENT_DATE < '2026-04-01';
```

March contains **849,338** rows. Disabling result reuse does not flush warehouse data.

### Step 4 — Inspect what Snowflake actually scanned

1. Open **Monitoring → Query History** in a second tab. Filter to your user and warehouse.
2. Open each `SELECT` by ID. Choose **Query Profile** and select the TableScan operator.
3. Copy elapsed time, bytes, partitions scanned, and total partitions into [References/observations.csv](References/observations.csv). Capture the percentage scanned from cache if it is present.
4. Compare scanned and total fractions. Date ordering should help prune partitions. A small time difference alone is inconclusive.

### Step 5 — Run C and D with identical SQL

Enable result reuse, then run the exact same `SELECT` twice without edits. Compare query IDs and scan evidence. Check that both totals match B.

```sql
ALTER SESSION SET USE_CACHED_RESULT=TRUE;
SELECT SUM(AMOUNT) AS TOTAL_INR, COUNT(*) AS INVOICES
FROM IDENTIFIER($LAB_SOURCE)
WHERE PAYMENT_DATE >= '2026-03-01' AND PAYMENT_DATE < '2026-04-01';
SELECT SUM(AMOUNT) AS TOTAL_INR, COUNT(*) AS INVOICES
FROM IDENTIFIER($LAB_SOURCE)
WHERE PAYMENT_DATE >= '2026-03-01' AND PAYMENT_DATE < '2026-04-01';
```

Result reuse is conditional. A reused result may lack a scan operator. Record unavailable metrics as `N/A`. A high warehouse-cache percentage alone does not establish result reuse.

### Step 6 — Restore your session

Run the statement below if the initial value was inherited. If you had an explicit session override, set it back to the saved `TRUE` or `FALSE` value instead.

```sql
ALTER SESSION UNSET USE_CACHED_RESULT;
```

### Completion check

Submit the completed observation log and one sentence explaining the scan difference between the full-year query and the March query. No particular speedup is required.

### Troubleshooting and reset

- If the session variable is missing, repeat Step 2 in the same file.
- Never suspend a shared warehouse for this exercise.
- Remove a private build only after review with `DROP TABLE LEARNER_01.L07_PAYMENTS;` in your assigned schema.

## Conclusion

You measured the work Snowflake performed and separated scan evidence from elapsed time. Partition pruning, warehouse cache, and persisted results are different mechanisms, and Query Profile is the place to tell them apart.

## Reference links

- [Monitor query activity with Query History](https://docs.snowflake.com/en/user-guide/ui-snowsight-activity)
- [Exploring execution times](https://docs.snowflake.com/en/user-guide/performance-query-exploring)
- [Using persisted query results](https://docs.snowflake.com/en/user-guide/querying-persisted-results)
- [Micro-partitions and data clustering](https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions)
- Lab SQL script: [References/lab.sql](References/lab.sql)
- Observation log: [References/observations.csv](References/observations.csv)
- Optional private build: [References/prepare.sql](References/prepare.sql)
