# Lab 05 — Property Portfolio Analytics Using SQL

**CBRE · AI Engineering Full Stack** · Module 02 · Slide 8 · 30 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will join the portfolio tables, calculate city-level occupancy and monthly rent, list unpaid invoices, and rank the three highest-rent properties in each city. You will also compare a common table expression with Snowflake’s `QUALIFY` clause.

## Topic overview

A **join** combines rows from related tables by matching keys. The grain of a query is the level of detail in each result row. Monthly property rent lives on `PROPERTIES`. Invoice amounts live on `PAYMENTS`. If you join payments to properties before summing rent, each building’s rent is repeated once per invoice.

**Aggregation** with `GROUP BY` produces one row per city or per property–tenant pair. A **window function** such as `ROW_NUMBER()` ranks rows inside a partition without collapsing the result. `QUALIFY` filters on that window result in the same statement.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema in all files before running them.
- Use `PROPERTIES` from Lab 02 and `TENANTS`, `LEASES`, and `PAYMENTS` from Lab 03.
- If those tables are missing, [References/restore.sql](References/restore.sql) recreates **all four** from embedded synthetic records. Run it only in a fresh private training schema, after checking its context.
- The matching SQL script is [References/lab.sql](References/lab.sql).
- Expected results are in [References/city-report.csv](References/city-report.csv), [References/open-invoices.csv](References/open-invoices.csv), and [References/top-three.csv](References/top-three.csv).

## Business scenario

The regional manager needs monthly rent, area-weighted occupancy, unpaid invoices, and the three highest-rent properties in each city. Monthly property rent is a snapshot. Invoice amounts are separate transactions. The two measures must be calculated at the correct level of detail.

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

### Step 2 — Check the join path

Follow `PAYMENT_ID` → `LEASE_ID` → `PROPERTY_ID` and `TENANT_ID`. Confirm that each payment contributes once.

```sql
SELECT COUNT(*) AS JOINED_ROWS, COUNT(DISTINCT P.PAYMENT_ID) AS PAYMENTS_SEEN
FROM PAYMENTS P JOIN LEASES L ON P.LEASE_ID=L.LEASE_ID
JOIN TENANTS T ON T.TENANT_ID=L.TENANT_ID
JOIN PROPERTIES B ON B.PROPERTY_ID=L.PROPERTY_ID;
```

Both values should be **50,000**. Resolve mismatches before summing.

### Step 3 — Measure occupancy and monthly rent

First calculate rent by city. Then add total and occupied square feet. Divide the sums so large buildings carry the proper weight. Use the complete query to check your work.

```sql
SELECT CITY, COUNT(*) AS BUILDINGS, SUM(TOTAL_AREA) AS AREA_SQFT,
 SUM(OCCUPIED_AREA) AS OCCUPIED_SQFT,
 ROUND(100.0*SUM(OCCUPIED_AREA)/NULLIF(SUM(TOTAL_AREA),0),2) AS OCCUPANCY_PCT,
 SUM(MONTHLY_RENT) AS MONTHLY_INR FROM PROPERTIES GROUP BY CITY ORDER BY CITY;
```

Compare with [References/city-report.csv](References/city-report.csv). Bengaluru has **200 buildings** and **75.77%** occupancy. Joining payments first would repeat property rent.

### Step 4 — Find unpaid invoices

Start with the four-way join. Keep `Pending` only. Include numeric IDs in the grouping so identical names cannot combine unrelated accounts.

```sql
SELECT B.PROPERTY_ID, B.PROPERTY_NAME, T.TENANT_ID, T.TENANT_NAME,
 COUNT(*) AS OPEN_INVOICES, SUM(P.AMOUNT) AS PENDING_INR
FROM PAYMENTS P JOIN LEASES L ON P.LEASE_ID=L.LEASE_ID
JOIN TENANTS T ON L.TENANT_ID=T.TENANT_ID
JOIN PROPERTIES B ON B.PROPERTY_ID=L.PROPERTY_ID
WHERE P.PAYMENT_STATUS='Pending'
GROUP BY B.PROPERTY_ID, B.PROPERTY_NAME, T.TENANT_ID, T.TENANT_NAME
ORDER BY PENDING_INR DESC, B.PROPERTY_ID, T.TENANT_ID;
```

Compare [References/open-invoices.csv](References/open-invoices.csv). Expect **4,425** property–tenant pairs and **₹523,417,800** pending overall.

### Step 5 — Rank within each city

Predict the row count. The ID breaks ties. First run the common table expression, then compare the Snowflake `QUALIFY` version.

```sql
WITH RANKED AS (
 SELECT CITY, PROPERTY_ID, PROPERTY_NAME, MONTHLY_RENT,
 ROW_NUMBER() OVER(PARTITION BY CITY ORDER BY MONTHLY_RENT DESC, PROPERTY_ID) AS RN
 FROM PROPERTIES
)
SELECT * FROM RANKED WHERE RN<=3 ORDER BY CITY,RN;
SELECT CITY, PROPERTY_ID, PROPERTY_NAME, MONTHLY_RENT,
 ROW_NUMBER() OVER(PARTITION BY CITY ORDER BY MONTHLY_RENT DESC, PROPERTY_ID) AS RN
FROM PROPERTIES QUALIFY RN<=3 ORDER BY CITY,RN;
```

Both queries return the same **15** rows. Compare [References/top-three.csv](References/top-three.csv).

### Completion check

Save the five city rows and the fifteen ranking rows. Change the rank cutoff to two and verify that ten rows remain.

### Troubleshooting and reset

- If totals inflate, compare joined rows with distinct IDs.
- Confirm that the date-independent rent report reads `PROPERTIES` alone.
- These queries are read-only. If the source tables are missing, run [References/restore.sql](References/restore.sql) in a fresh private schema.

## Conclusion

You matched each business metric to the correct level of detail, joined payments through leases to tenants and properties, and tested two ranking patterns that return the same top-three result.

## Reference links

- [QUALIFY](https://docs.snowflake.com/en/sql-reference/constructs/qualify)
- [Window functions](https://docs.snowflake.com/en/sql-reference/functions-analytic)
- [JOIN](https://docs.snowflake.com/en/sql-reference/constructs/join)
- Lab SQL script: [References/lab.sql](References/lab.sql)
- Recovery script: [References/restore.sql](References/restore.sql)
- Expected results: [city-report.csv](References/city-report.csv), [open-invoices.csv](References/open-invoices.csv), [top-three.csv](References/top-three.csv)
