# Lab 01 — Create Your Snowflake Environment

**CBRE · AI Engineering Full Stack** · Module 01 · Slide 15 · 25 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will sign in to Snowsight, confirm your working context, create a small property register, and check the loaded records against known totals. The exercise establishes the session habits you will use in every later lab.

## Topic overview

Snowflake separates storage, compute, and cloud services. A **virtual warehouse** supplies the compute that runs your SQL. A **database** and **schema** identify where tables live. **Snowsight** is the web interface you will use to write SQL, inspect results, and manage objects.

Before you load a large extract, it is good practice to confirm the session context and prove that a small, known sample can be stored and queried correctly. That check prevents later labs from running in the wrong schema or against the wrong warehouse.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- Your trainer must supply the account URL, login, role, warehouse, and database.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema before you run SQL.
- Use an assigned precreated schema, or confirm that you have permission to create your own schema.
- No download or local software is required for this lab.
- The matching SQL script is [References/lab.sql](References/lab.sql).

## Business scenario

A portfolio team wants to check three property records before accepting a much larger extract. You will create a private register, insert the three known buildings, and confirm the row count, monthly rent total, and occupancy percentages.

## Detailed steps

Open **Projects → Workspaces → My Workspace**. Select **+ → SQL File**. Paste one SQL block at a time, or copy [References/lab.sql](References/lab.sql) into the editor. Select the intended statement and press **Ctrl+Enter** (Windows) or **Cmd+Enter** (Mac). Keep the same SQL session. **Do not run the whole file at once.** Rerunning setup can replace this lab’s training objects.

### Step 1 — Check your working context

Run the following statements in order. Confirm your assigned role, warehouse, database, and schema in the result before continuing. If any value is wrong, stop and correct the selection.

```sql
USE WAREHOUSE TRAINING_WH;
USE DATABASE CBRE_TRAINING_DB;
-- Skip the CREATE statement if the trainer has already created your schema.
CREATE SCHEMA IF NOT EXISTS LEARNER_01;
USE SCHEMA LEARNER_01;
SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();
```

### Step 2 — Define the register

A warehouse provides compute. The database and schema identify where the table lives. Inspect the seven columns and the precision of the area and rent fields. Areas use square feet, and rent uses INR per month.

```sql
CREATE OR REPLACE TABLE PROPERTY_SAMPLE (
  PROPERTY_ID INT,
  PROPERTY_NAME VARCHAR,
  CITY VARCHAR,
  PROPERTY_TYPE VARCHAR,
  TOTAL_AREA NUMBER(12,2),
  OCCUPIED_AREA NUMBER(12,2),
  MONTHLY_RENT NUMBER(14,2)
);
DESC TABLE PROPERTY_SAMPLE;
```

### Step 3 — Add three known properties

Run the insert once. This small sample stays separate from the full `PROPERTIES` table used later.

```sql
INSERT INTO PROPERTY_SAMPLE VALUES
 (101,'Business Tower','Gurugram','Office',10000,8500,500000),
 (102,'Tech Park','Bengaluru','Office',20000,18000,1200000),
 (103,'Commercial Plaza','Mumbai','Retail',15000,12000,900000);
SELECT * FROM PROPERTY_SAMPLE ORDER BY PROPERTY_ID;
```

### Step 4 — Check the import

Predict the total first. Run each statement and compare the output.

```sql
SELECT COUNT(*) AS ROWS_LOADED, COUNT(DISTINCT PROPERTY_ID) AS IDS,
 SUM(MONTHLY_RENT) AS MONTHLY_INR FROM PROPERTY_SAMPLE;
SELECT PROPERTY_NAME, ROUND(100*OCCUPIED_AREA/NULLIF(TOTAL_AREA,0),2) AS OCCUPANCY_PCT
FROM PROPERTY_SAMPLE ORDER BY PROPERTY_ID;
```

Expected totals are **3 rows, 3 IDs, and ₹2,600,000**. The occupancy percentages in ID order are **85, 90, and 80**. `NULLIF` prevents division by zero.

### Completion check

Save the query result. Identify which object supplies compute and which object stores the rows.

### Troubleshooting and reset

- If schema creation is denied, use the trainer-provisioned schema and continue from `USE SCHEMA`.
- Six rows indicate that the insert ran twice. Repeat Steps 2–4 once.
- Leave the schema available for the next lab.

## Conclusion

You verified the execution context, created a typed table, loaded three known records, and checked both the record count and a business total. Those same checks apply when you later load larger files.

## Reference links

- [Workspaces in Snowsight](https://docs.snowflake.com/en/user-guide/ui-snowsight/workspaces)
- [Snowflake virtual warehouses](https://docs.snowflake.com/en/user-guide/warehouses)
- [CREATE TABLE](https://docs.snowflake.com/en/sql-reference/sql/create-table)
- Lab SQL script: [References/lab.sql](References/lab.sql)
