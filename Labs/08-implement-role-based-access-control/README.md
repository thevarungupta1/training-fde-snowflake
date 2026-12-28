# Lab 08 — Implement Role Based Access Control

**CBRE · AI Engineering Full Stack** · Module 02 · Slide 23 · 15 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will test two read-only roles against isolated synthetic tables. You will query the same fully qualified objects, record one expected authorization error, and confirm that a finance role can inherit directory access from a property role.

## Topic overview

Snowflake uses **role-based access control**. Privileges are granted to roles, and roles are granted to users. The **primary role** in a session determines which privileges apply. **Secondary roles** can add more privileges unless you disable them with `USE SECONDARY ROLES NONE`.

A missing privilege often appears as “object does not exist or not authorized.” That message can mean either a missing object or a denied grant. Switching to a role that should have access is the way to tell those cases apart. Role hierarchy lets a finance role inherit the property directory without duplicating every grant.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema in all files before running them.
- The trainer must run [References/trainer.sql](References/trainer.sql) once in a dedicated sandbox and assign both test roles to your user.
- Record your original learner role. Use a fresh SQL session.
- The matching SQL script is [References/lab.sql](References/lab.sql).

## Business scenario

Property analysts need a building directory. Finance analysts also need payment values. You will verify both the permitted path and the restricted path, then restore your original learner role before Lab 09.

## Detailed steps

Open **Projects → Workspaces → My Workspace**. Select **+ → SQL File**. Paste one SQL block at a time, or copy [References/lab.sql](References/lab.sql) into the editor. Select the intended statement and press **Ctrl+Enter** (Windows) or **Cmd+Enter** (Mac). Keep the same SQL session. **Do not run the whole file at once.** Run each statement individually, including the expected error.

### Step 1 — Check your working context

Run the following statements in order. Confirm your assigned role, warehouse, database, and schema in the result before continuing. If any value is wrong, stop and correct the selection.

```sql
USE WAREHOUSE TRAINING_WH;
USE DATABASE CBRE_TRAINING_DB;
USE SCHEMA LEARNER_01;
SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();
```

### Step 2 — Isolate the property role

Disable secondary roles in this session so that only the active role is tested. Run all role tests in this same session.

```sql
USE SECONDARY ROLES NONE;
USE ROLE CBRE_L08_PROPERTY;
USE WAREHOUSE TRAINING_WH;
SELECT CURRENT_ROLE(), CURRENT_SECONDARY_ROLES();
SELECT * FROM CBRE_TRAINING_DB.L08_DEMO.PROPERTIES ORDER BY PROPERTY_ID;
```

Expect two properties. If the directory query fails, resolve role access before testing payments.

### Step 3 — Test the boundary

Execute only the next statement. Save the expected authorization error, then proceed manually to the next step.

```sql
SELECT * FROM CBRE_TRAINING_DB.L08_DEMO.PAYMENTS;
```

An “object does not exist or not authorized” message is expected. If payment data appears, stop and ask the trainer to review grants, including `PUBLIC`.

### Step 4 — Verify the same object as Finance

Repeat the same query to distinguish a missing table from an access denial. Finance inherits directory access through the property role.

```sql
USE ROLE CBRE_L08_FINANCE;
SELECT CURRENT_ROLE();
SELECT * FROM CBRE_TRAINING_DB.L08_DEMO.PAYMENTS;
SELECT SUM(AMOUNT) AS TOTAL_INR FROM CBRE_TRAINING_DB.L08_DEMO.PAYMENTS;
SELECT COUNT(*) FROM CBRE_TRAINING_DB.L08_DEMO.PROPERTIES;
```

Two payments should total **₹60,000**. Both properties remain visible.

### Step 5 — Leave the test session

Save your results and close the dedicated session. Open a new SQL file, reselect your original learner role, and verify `CURRENT_ROLE()` before Lab 09. If the session persists, use `USE ROLE` with your recorded role and restore your original secondary-role setting.

### Completion check

Record three outcomes: directory allowed, payments denied, and payments allowed. Explain why the finance role can also read the directory.

### Troubleshooting and reset

- If a role is missing, verify that the trainer assigned it to your Snowflake user.
- Do not grant yourself extra access.
- A failure under both roles is inconclusive. Ask the trainer to confirm that the demo objects exist.

## Conclusion

You proved a read boundary by changing the active role while querying the same fully qualified object. You also confirmed that role hierarchy can share directory access without exposing payment values to the property role.

## Reference links

- [USE SECONDARY ROLES](https://docs.snowflake.com/en/sql-reference/sql/use-secondary-roles)
- [Overview of access control](https://docs.snowflake.com/en/user-guide/security-access-control-overview)
- [USE ROLE](https://docs.snowflake.com/en/sql-reference/sql/use-role)
- Lab SQL script: [References/lab.sql](References/lab.sql)
- Trainer setup (class preparation): [References/trainer.sql](References/trainer.sql)
