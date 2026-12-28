# Lab 02 — Load CSV Files Using an Internal Stage

**CBRE · AI Engineering Full Stack** · Module 01 · Slide 20 · 30 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will stage a CSV file, inspect it before loading, load it into a table, and observe how Snowflake treats a repeated load of the same file. You will also reconcile the loaded snapshot against expected business totals.

## Topic overview

An **internal stage** is a Snowflake-managed location that holds files until you load them. A **file format** tells Snowflake how to parse those files, including whether to skip a header row and how to treat quoted fields. **COPY INTO** reads the staged file and writes rows into a table.

Snowflake records load history for each table and file. If you immediately repeat `COPY INTO` for a file that already loaded successfully, Snowflake skips that file and does not insert the rows again. Load history does not enforce uniqueness of business keys across different files.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema in all files before running them.
- You need privileges to create tables, file formats, and stages in your schema.
- Use [References/properties.csv](References/properties.csv) from this lab folder. No Lab 01 table is required.
- The matching SQL script is [References/lab.sql](References/lab.sql).

## Business scenario

The property team supplied a new snapshot of the portfolio. You need exactly one row per building, even if someone repeats the import of the same file. After the load, you will confirm the row count, city count, and total monthly rent.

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

### Step 2 — Prepare the destination

Create the target table first. The file format skips one header row in each file. The stage holds files until you load them.

```sql
CREATE OR REPLACE TABLE PROPERTIES (
  PROPERTY_ID INT,
  PROPERTY_NAME VARCHAR,
  CITY VARCHAR,
  PROPERTY_TYPE VARCHAR,
  TOTAL_AREA NUMBER(12,2),
  OCCUPIED_AREA NUMBER(12,2),
  MONTHLY_RENT NUMBER(14,2)
);
CREATE OR REPLACE FILE FORMAT LAB_CSV TYPE = CSV
  SKIP_HEADER = 1 FIELD_OPTIONALLY_ENCLOSED_BY = '"'
  ERROR_ON_COLUMN_COUNT_MISMATCH = TRUE DATE_FORMAT = 'YYYY-MM-DD';
CREATE STAGE IF NOT EXISTS PROPERTY_STAGE FILE_FORMAT = LAB_CSV;
```

### Step 3 — Upload the file

1. In Snowsight, choose **Ingestion → Add Data → Load files into a Stage**.
2. Browse to this lab’s `References` folder and select [properties.csv](References/properties.csv). Keep the original headers and file name.
3. Select **CBRE_TRAINING_DB → your schema → PROPERTY_STAGE**. Leave the path empty and choose **Upload**.
4. Wait for success, then return to your SQL file. If the uploader added a suffix or folder, use the exact relative name from `LIST` in later file selections.

### Step 4 — Preview the source

Check the path and verify that the first field is a numeric ID and the seventh field is rent. The `$` positions refer to fields in each CSV row.

```sql
LIST @PROPERTY_STAGE;
SELECT $1 AS ID, $2 AS BUILDING, $3 AS CITY, $7 AS RENT
FROM @PROPERTY_STAGE (FILE_FORMAT => 'LAB_CSV', PATTERN => '.*properties[.]csv([.]gz)?')
LIMIT 5;
```

### Step 5 — Load the snapshot

Check the returned status, rows parsed, and rows loaded. Abort on malformed data so a partial snapshot cannot be mistaken for a complete one.

```sql
COPY INTO PROPERTIES FROM @PROPERTY_STAGE
FILES = ('properties.csv') FILE_FORMAT = (FORMAT_NAME = 'LAB_CSV')
ON_ERROR = 'ABORT_STATEMENT';
```

### Step 6 — Repeat only the COPY

Do not recreate the table or change the file. Run the same `COPY` immediately. Check the table afterwards.

```sql
COPY INTO PROPERTIES FROM @PROPERTY_STAGE
FILES = ('properties.csv') FILE_FORMAT = (FORMAT_NAME = 'LAB_CSV')
ON_ERROR = 'ABORT_STATEMENT';
SELECT COUNT(*) AS ROWS_LOADED, COUNT(DISTINCT PROPERTY_ID) AS UNIQUE_IDS,
 COUNT(DISTINCT CITY) AS CITIES, SUM(MONTHLY_RENT) AS TOTAL_INR FROM PROPERTIES;
```

Expect **1,000 rows, 1,000 IDs, 5 cities, and ₹772,516,000**. The repeat should load zero additional rows. File history does not enforce business-key uniqueness across new files.

### Completion check

Capture both `COPY` results and the reconciliation totals. Keep `PROPERTIES` for Labs 05 and 09.

### Troubleshooting and reset

- If no file matches, inspect `LIST` for case, suffix, and subfolder.
- If the count is wrong, repeat from Step 2 using the original file.
- Recreating the target table resets its load history.

## Conclusion

You used an internal stage to inspect a file before loading it, loaded a complete property snapshot, and demonstrated how an immediate retry of the same file behaves. Keep `PROPERTIES` available for the analytics labs.

## Reference links

- [Staging files using Snowsight](https://docs.snowflake.com/en/user-guide/data-load-local-file-system-stage-ui)
- [COPY INTO <table>](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)
- [Querying data in staged files](https://docs.snowflake.com/en/user-guide/querying-stage)
- Sample file: [References/properties.csv](References/properties.csv)
- Lab SQL script: [References/lab.sql](References/lab.sql)
