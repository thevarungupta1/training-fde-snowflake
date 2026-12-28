# Lab 03 — Load Enterprise Data from Amazon S3

**CBRE · AI Engineering Full Stack** · Module 01 · Slide 22 · 30 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will read three related extracts from an external stage, load them in dependency order, and check that every payment can be traced to a lease and a tenant. If the shared S3 stage is unavailable, you will use an internal-stage fallback that loads the same files.

## Topic overview

An **external stage** points Snowflake at files that remain in cloud storage, such as Amazon S3. A **storage integration** lets Snowflake read those files without placing cloud keys in learner SQL. After the files are visible, `COPY INTO` loads them into tables in the same way as an internal stage.

Related extracts should be loaded in dependency order. A payment belongs to a lease. A lease identifies a property and a tenant. After loading, you should confirm both row counts and referential links. An inner join can silently drop a payment if its parent lease or tenant is missing.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema in all files before running them.
- Your trainer should complete [References/trainer-setup.md](References/trainer-setup.md) before class.
- The source files are [References/tenants.csv](References/tenants.csv), [References/leases.csv](References/leases.csv), and [References/payments.csv](References/payments.csv).
- You need privileges to create tables and file formats in your schema.
- The matching SQL script is [References/lab.sql](References/lab.sql).

## Business scenario

A finance team exports lease transactions to a private S3 prefix. A payment belongs to a lease, and the lease identifies the property and tenant. You do not need an individual AWS login. After the load, finance needs confirmation that every payment still joins to a valid lease and tenant.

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

### Step 2 — Inspect the shared S3 location

Use the external stage to list the files. This stage points at a cloud location. No cloud keys go into your SQL.

```sql
LIST @CBRE_TRAINING_DB.SHARED.CBRE_S3_STAGE;
```

Confirm all three file names at the stage root. If the list succeeds, skip Step 3. If the stage is unavailable, use Step 3 and mark your result as an internal-stage simulation.

### Step 3 — Optional fallback only

Create the stage below, then upload the files using the instructions after the SQL.

```sql
CREATE STAGE IF NOT EXISTS LOCAL_EXPORTS;
```

1. In Snowsight, choose **Ingestion → Add Data → Load files into a Stage**.
2. Browse to this lab’s `References` folder and select all three CSV files. Keep the original headers and names.
3. Select **CBRE_TRAINING_DB → your schema → LOCAL_EXPORTS**. Leave the path empty and choose **Upload**.
4. Wait for success, then return to your SQL file. If the uploader added a suffix or folder, use the exact relative name from `LIST` in later file selections.

Run `LIST @LOCAL_EXPORTS;`. Replace every `@CBRE_TRAINING_DB.SHARED.CBRE_S3_STAGE` below with `@LOCAL_EXPORTS`. This tests loading. It does not verify AWS permissions.

### Step 4 — Create the three tables

Review how `PAYMENT_DATE` is typed and where each key appears. `AMOUNT` is INR for one invoice. The status indicates whether the invoice was collected.

```sql
CREATE OR REPLACE FILE FORMAT LAB_CSV TYPE = CSV
  SKIP_HEADER = 1 FIELD_OPTIONALLY_ENCLOSED_BY = '"'
  ERROR_ON_COLUMN_COUNT_MISMATCH = TRUE DATE_FORMAT = 'YYYY-MM-DD';
CREATE OR REPLACE TABLE TENANTS (
  TENANT_ID INT,
  TENANT_NAME VARCHAR
);
CREATE OR REPLACE TABLE LEASES (
  LEASE_ID INT,
  PROPERTY_ID INT,
  TENANT_ID INT
);
CREATE OR REPLACE TABLE PAYMENTS (
  PAYMENT_ID INT,
  LEASE_ID INT,
  PAYMENT_DATE DATE,
  AMOUNT NUMBER(14,2),
  PAYMENT_STATUS VARCHAR
);
```

### Step 5 — Load one file at a time

Run each `COPY` separately. Confirm `LOADED` before proceeding. Record parsed and loaded rows for each file.

```sql
COPY INTO TENANTS FROM @CBRE_TRAINING_DB.SHARED.CBRE_S3_STAGE
 FILES = ('tenants.csv') FILE_FORMAT = (FORMAT_NAME = 'LAB_CSV')
 ON_ERROR = 'ABORT_STATEMENT';
COPY INTO LEASES FROM @CBRE_TRAINING_DB.SHARED.CBRE_S3_STAGE
 FILES = ('leases.csv') FILE_FORMAT = (FORMAT_NAME = 'LAB_CSV')
 ON_ERROR = 'ABORT_STATEMENT';
COPY INTO PAYMENTS FROM @CBRE_TRAINING_DB.SHARED.CBRE_S3_STAGE
 FILES = ('payments.csv') FILE_FORMAT = (FORMAT_NAME = 'LAB_CSV')
 ON_ERROR = 'ABORT_STATEMENT';
```

Expect **5,000 tenants, 10,000 leases, and 50,000 payments**.

### Step 6 — Check key integrity

A missing parent can silently remove a payment from an inner join. Verify counts and IDs first, then check both links.

```sql
SELECT 'tenants' AS ENTITY, COUNT(*) AS N, COUNT(DISTINCT TENANT_ID) AS IDS FROM TENANTS
UNION ALL SELECT 'leases', COUNT(*), COUNT(DISTINCT LEASE_ID) FROM LEASES
UNION ALL SELECT 'payments', COUNT(*), COUNT(DISTINCT PAYMENT_ID) FROM PAYMENTS;
SELECT COUNT(*) AS BROKEN_LINKS FROM PAYMENTS P
LEFT JOIN LEASES L ON P.LEASE_ID = L.LEASE_ID
LEFT JOIN TENANTS T ON T.TENANT_ID = L.TENANT_ID
WHERE L.LEASE_ID IS NULL OR T.TENANT_ID IS NULL;
```

### Completion check

Counts must match distinct IDs for all three files, and `BROKEN_LINKS` must be **0**. Save the `LIST` and `COPY` results with the source type you used.

### Troubleshooting and reset

- If `LIST` succeeds but `COPY` fails, check read access on the S3 objects and the exact relative file names.
- Recreate only an affected training table and repeat its `COPY`.
- Keep the tables for Lab 05.

## Conclusion

You listed files on an external stage, loaded tenants, leases, and payments in dependency order, and reconciled the extracts. The same integrity check protects later joins in Lab 05.

## Reference links

- [Copying data from an S3 stage](https://docs.snowflake.com/en/user-guide/data-load-s3-copy)
- [Configuring secure access to Amazon S3](https://docs.snowflake.com/en/user-guide/data-load-s3-config-storage-integration)
- [COPY INTO <table>](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)
- Source files: [tenants.csv](References/tenants.csv), [leases.csv](References/leases.csv), [payments.csv](References/payments.csv)
- Lab SQL script: [References/lab.sql](References/lab.sql)
- Trainer setup (class preparation): [References/trainer-setup.md](References/trainer-setup.md)
