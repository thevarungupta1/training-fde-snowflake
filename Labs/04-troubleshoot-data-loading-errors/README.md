# Lab 04 — Troubleshoot Data Loading Errors

**CBRE · AI Engineering Full Stack** · Module 01 · Slide 24 · 10 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will inspect a malformed property file before writing any rows, load only the valid records, and produce a correction list for the rejected rows. The clean `PROPERTIES` table from Lab 02 stays untouched.

## Topic overview

`COPY INTO` can run in **validation mode** before it writes to a table. `VALIDATION_MODE = 'RETURN_ALL_ERRORS'` reports conversion problems and leaves the target table unchanged. During a real load, `ON_ERROR = 'CONTINUE'` accepts valid rows and skips invalid ones. `ON_ERROR = 'ABORT_STATEMENT'` stops the load if any row fails.

`TRY_TO_NUMBER` returns `NULL` when a value cannot be converted. That function is useful when you read the original staged file as text and build a correction list. After a partial load, reloading the entire corrected file into the same table can duplicate the rows that already succeeded.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema in all files before running them.
- Use [References/properties_invalid.csv](References/properties_invalid.csv).
- You need privileges to create tables, file formats, and stages in your schema.
- The matching SQL script is [References/lab.sql](References/lab.sql).

## Business scenario

An incoming file contains malformed property IDs and rent values. Finance needs an exact count of accepted and rejected records, plus a list of the original values that must be corrected. The clean property register from Lab 02 must remain unchanged.

## Detailed steps

Open **Projects → Workspaces → My Workspace**. Select **+ → SQL File**. Paste one SQL block at a time, or copy [References/lab.sql](References/lab.sql) into the editor. Select the intended statement and press **Ctrl+Enter** (Windows) or **Cmd+Enter** (Mac). Keep the same SQL session. **Do not run the whole file at once.** Some steps require actions outside the editor. Rerunning setup can replace this lab’s training objects.

### Step 1 — Check your working context

Run the following statements in order. Confirm your assigned role, warehouse, database, and schema in the result before continuing. If any value is wrong, stop and correct the selection.

```sql
USE WAREHOUSE TRAINING_WH;
USE DATABASE CBRE_TRAINING_DB;
USE SCHEMA LEARNER_01;
SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();
```

### Step 2 — Isolate the batch

Create a fresh target. Keep all malformed rows out of `PROPERTIES`.

```sql
CREATE OR REPLACE FILE FORMAT LAB_CSV TYPE = CSV
  SKIP_HEADER = 1 FIELD_OPTIONALLY_ENCLOSED_BY = '"'
  ERROR_ON_COLUMN_COUNT_MISMATCH = TRUE DATE_FORMAT = 'YYYY-MM-DD';
CREATE OR REPLACE TABLE L04_BATCH (
  PROPERTY_ID INT,
  PROPERTY_NAME VARCHAR,
  CITY VARCHAR,
  PROPERTY_TYPE VARCHAR,
  TOTAL_AREA NUMBER(12,2),
  OCCUPIED_AREA NUMBER(12,2),
  MONTHLY_RENT NUMBER(14,2)
);
CREATE STAGE IF NOT EXISTS L04_STAGE FILE_FORMAT = LAB_CSV;
```

### Step 3 — Stage the bad batch

1. In Snowsight, choose **Ingestion → Add Data → Load files into a Stage**.
2. Browse to this lab’s `References` folder and select [properties_invalid.csv](References/properties_invalid.csv). Keep the original headers and file name.
3. Select **CBRE_TRAINING_DB → your schema → L04_STAGE**. Leave the path empty and choose **Upload**.
4. Wait for success, then return to your SQL file. If the uploader added a suffix or folder, use the exact relative name from `LIST` in later file selections.

```sql
LIST @L04_STAGE;
```

### Step 4 — Validate before writing

Inspect the errors. Save a sample error, rejected record, and column. Execute the count separately.

```sql
COPY INTO L04_BATCH FROM @L04_STAGE
 FILES = ('properties_invalid.csv') FILE_FORMAT = (FORMAT_NAME = 'LAB_CSV')
 VALIDATION_MODE = 'RETURN_ALL_ERRORS';
SELECT COUNT(*) FROM L04_BATCH;
```

Expect five `ABC` IDs and five `XYZ` rents across ten rows. The table is still empty.

### Step 5 — Accept the valid rows

Run `COPY` once. Record rows parsed, rows loaded, and errors seen. `CONTINUE` is appropriate here because you will explicitly reconcile the rejects.

```sql
COPY INTO L04_BATCH FROM @L04_STAGE
 FILES = ('properties_invalid.csv') FILE_FORMAT = (FORMAT_NAME = 'LAB_CSV')
 ON_ERROR = 'CONTINUE';
SELECT COUNT(*) AS ACCEPTED, 100-COUNT(*) AS REJECTED FROM L04_BATCH;
```

### Step 6 — Build a correction list

Read the original file as text. `TRY_TO_NUMBER` returns `NULL` for these invalid fields. Export this result for follow-up.

```sql
SELECT METADATA$FILE_ROW_NUMBER AS FILE_ROW, $1 AS ORIGINAL_ID, $7 AS ORIGINAL_RENT
FROM @L04_STAGE/properties_invalid.csv (FILE_FORMAT => 'LAB_CSV')
WHERE TRY_TO_NUMBER($1) IS NULL OR TRY_TO_NUMBER($7) IS NULL
ORDER BY FILE_ROW;
```

### Completion check

Show **100 = 90 accepted + 10 rejected**. Explain why reloading all 100 corrected records into the same target could duplicate the 90 good rows.

### Troubleshooting and reset

- If the table already contains rows before validation, repeat Step 2.
- Use the same exact staged file name in both `COPY` statements and the staged `SELECT`.

## Conclusion

You separated file validation from ingestion, loaded only the valid rows, and produced an actionable correction list. That pattern keeps a clean register safe while a bad batch is investigated.

## Reference links

- [COPY INTO <table>](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)
- [TRY_TO_NUMBER](https://docs.snowflake.com/en/sql-reference/functions/try_to_decimal)
- [Querying data in staged files](https://docs.snowflake.com/en/user-guide/querying-stage)
- Sample file: [References/properties_invalid.csv](References/properties_invalid.csv)
- Lab SQL script: [References/lab.sql](References/lab.sql)
