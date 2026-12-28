# Lab 09 — Transform Property Data with Snowpark

**CBRE · AI Engineering Full Stack** · Module 02 · Slide 26 · 25 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will build a Snowpark DataFrame transformation, save a city summary, and compare the saved output with an independent SQL calculation. An optional challenge asks you to report occupancy for the full portfolio.

## Topic overview

**Snowpark** is Snowflake’s developer library for building transformations in Python. A DataFrame describes a query plan. Filters, grouping, and aggregation are defined first. An **action**, such as `show()`, `count()`, or `save_as_table()`, sends that plan to Snowflake for execution.

In Workspaces, a Python file runs from start to finish when you select **Run**. The SQL warehouse alone does not provide the Python runtime. You must connect the file to the trainer-approved notebook service. After the summary is saved, SQL should independently confirm that the persisted rows match the business rule.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema in all files before running them.
- Use `PROPERTIES` from Lab 02, or run [References/restore.sql](References/restore.sql) in a fresh sandbox. The restore script replaces `PROPERTIES` with 1,000 rows.
- You need an approved Workspaces notebook service, Snowpark Python, and table creation access.
- The matching files are [References/lab.sql](References/lab.sql) and [References/revenue.py](References/revenue.py).
- Expected results are in [References/expected-summary.csv](References/expected-summary.csv). The optional challenge uses [References/challenge.csv](References/challenge.csv) and [References/solution.sql](References/solution.sql).

## Business scenario

The leasing team wants a reusable monthly report limited to buildings with monthly rent strictly above ₹500,000. The report measures listed monthly rent from the property snapshot. After the Snowpark job writes the summary, you will prove that the saved table matches an independent SQL calculation.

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

### Step 2 — Check the input

If you are starting from scratch, run the context-adjusted restore script first. Confirm the threshold and the expected number of eligible buildings.

```sql
SELECT COUNT(*) AS ALL_BUILDINGS, COUNT_IF(MONTHLY_RENT>500000) AS ELIGIBLE
FROM PROPERTIES;
```

Expect **1,000** buildings and **726** eligible buildings.

### Step 3 — Open a Python file

1. In **Projects → Workspaces**, choose **+ → File** and name it `revenue.py`, or use **Upload Files** to upload [References/revenue.py](References/revenue.py).
2. Choose the trainer-approved notebook service when prompted. Confirm the connection and learner role. The SQL warehouse alone does not provide the Python runtime.
3. Replace the example schema in the Python file.
4. Workspaces runs the entire Python file. For the first pass, comment out sections 3 and 4, select **Run**, and inspect **Tools → Output**. Check the schema and five sample rows before you continue.

### Step 4 — Build and inspect the report

Uncomment section 3 and run the file again. Identify where Snowpark describes transformations and where an action triggers execution. The comparison excludes ₹500,000 exactly. Compare each city against [References/expected-summary.csv](References/expected-summary.csv).

Full Python listing for reference, including the write in the next step.

```python
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.functions import col, count, sum as sf_sum

# 1. Check context before writing anything.
session = get_active_session()
schema = "LEARNER_01"
session.use_warehouse("TRAINING_WH")
session.use_database("CBRE_TRAINING_DB")
session.use_schema(schema)
session.sql("SELECT CURRENT_ROLE(), CURRENT_DATABASE(), CURRENT_SCHEMA()").show()

# 2. Confirm the original snapshot.
properties = session.table("PROPERTIES")
assert properties.count() == 1000, "Check the Lab 02 dataset"
properties.limit(5).show()

# 3. Define the filtered aggregate.
eligible = properties.filter(col("MONTHLY_RENT") > 500000)
report = eligible.group_by("CITY").agg(
    count("PROPERTY_ID").alias("BUILDINGS"),
    sf_sum("MONTHLY_RENT").alias("TOTAL_REVENUE")
)
report.sort("CITY").show()
assert report.count() == 5

# 4. Replace only this lab's output in your own schema.
report.write.mode("overwrite").save_as_table("CITY_REVENUE_SUMMARY")
session.table("CITY_REVENUE_SUMMARY").sort("CITY").show()
```

### Step 5 — Publish the summary

Confirm that the destination belongs to your learner schema. Uncomment section 4 and run the full file. Overwrite replaces the training summary. Return to the SQL file and verify the persisted rows.

```sql
SELECT * FROM CITY_REVENUE_SUMMARY ORDER BY CITY;
```

Expect five rows and **₹681,247,000** across the cities.

### Step 6 — Check both directions

Compare the SQL calculation with the saved rows. A difference in either direction identifies a missing, extra, or changed result.

```sql
WITH EXPECTED AS (
SELECT CITY, COUNT(*) AS BUILDINGS, SUM(MONTHLY_RENT) AS TOTAL_REVENUE
FROM PROPERTIES WHERE MONTHLY_RENT>500000 GROUP BY CITY
), ACTUAL AS (SELECT CITY, BUILDINGS, TOTAL_REVENUE FROM CITY_REVENUE_SUMMARY),
MISSING AS (SELECT * FROM EXPECTED MINUS SELECT * FROM ACTUAL),
EXTRA AS (SELECT * FROM ACTUAL MINUS SELECT * FROM EXPECTED)
SELECT 'MISSING' AS ISSUE, MISSING.* FROM MISSING
UNION ALL SELECT 'EXTRA', EXTRA.* FROM EXTRA;
```

Expect zero differences. Confirm five rows separately because `MINUS` removes duplicates.

### Step 7 — Optional final challenge · Slide 27, 10 minutes

Using **all** properties, report building count, total area, occupied area, portfolio occupancy, and monthly rent per city. Calculate occupancy as 100 × occupied area summed across buildings divided by total area summed across buildings. Compare with [References/challenge.csv](References/challenge.csv) before reviewing [References/solution.sql](References/solution.sql).

### Completion check

Save your Python script, the five summary rows, and the zero-difference result. Disconnect from the notebook service after the exercise, following the trainer’s instructions.

### Troubleshooting and reset

- If `get_active_session` fails, reconnect the Python file to the notebook service.
- For a permission error, compare the Python role and schema with SQL.
- Without the notebook service you can compute the SQL reference, but the Python exercise remains incomplete.
- If `PROPERTIES` is missing, run [References/restore.sql](References/restore.sql) after replacing `LEARNER_01`.

## Conclusion

You translated a business condition into a Snowpark plan, persisted the city summary, and independently reconciled the saved rows with SQL. That check is the same discipline used for production transformations.

## Reference links

- [Python files in Workspaces](https://docs.snowflake.com/en/user-guide/ui-workspaces-python)
- [Snowpark Developer Guide for Python](https://docs.snowflake.com/en/developer-guide/snowpark/python/index)
- [Working with DataFrames in Snowpark Python](https://docs.snowflake.com/en/developer-guide/snowpark/python/working-with-dataframes)
- Python script: [References/revenue.py](References/revenue.py)
- Lab SQL script: [References/lab.sql](References/lab.sql)
- Recovery script: [References/restore.sql](References/restore.sql)
- Expected summary: [References/expected-summary.csv](References/expected-summary.csv)
- Optional challenge: [References/challenge.csv](References/challenge.csv) and [References/solution.sql](References/solution.sql)
