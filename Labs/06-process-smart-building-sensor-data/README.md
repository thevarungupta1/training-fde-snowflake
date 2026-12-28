# Lab 06 — Process Smart Building Sensor Data

**CBRE · AI Engineering Full Stack** · Module 02 · Slide 11 · 12 minutes

[Lab index](../README.md) · [Program handbook](../../README.md)

## Description

In this lab you will store nested JSON events, expand each building’s sensor array into individual readings, and apply a temperature review rule. Humidity values use a different unit and must stay out of the temperature filter.

## Topic overview

Snowflake stores semi-structured data in the **VARIANT** type. JSON keys are case-sensitive. The colon path, such as `EVENT_DATA:property_id`, reads a field from a VARIANT value. A cast such as `::INT` converts that field to a SQL type.

**FLATTEN** turns an array into one row per element. `LATERAL FLATTEN` keeps the parent row available, so each sensor reading can retain its building ID. After the nested array is expanded, you can filter by sensor type and numeric threshold with ordinary SQL.

## Prerequisites

- Sign in to the training Snowsight account with your assigned learner role. Use only your sandbox.
- The examples use `TRAINING_WH`, `CBRE_TRAINING_DB`, and `LEARNER_01`. Replace **every** occurrence of `LEARNER_01` with your assigned schema in all files before running them.
- You need privileges to create tables in your schema.
- Review [References/events.json](References/events.json). The same JSON is reproduced inside the SQL, so this lab does not require a file upload.
- The matching SQL script is [References/lab.sql](References/lab.sql).

## Business scenario

Facilities staff want to review buildings where temperature exceeds 30°C. Humidity uses a different unit and must never trigger this rule. You will expand the nested sensor readings and return only the buildings that meet the temperature condition.

## Detailed steps

Open **Projects → Workspaces → My Workspace**. Select **+ → SQL File**. Paste one SQL block at a time, or copy [References/lab.sql](References/lab.sql) into the editor. Select the intended statement and press **Ctrl+Enter** (Windows) or **Cmd+Enter** (Mac). Keep the same SQL session. **Do not run the whole file at once.** Rerunning setup can replace this lab’s training objects.

### Step 1 — Check your working context

Run the following statements in order. Confirm your assigned role, warehouse, database, and schema in the result before continuing. If any value is wrong, stop and correct the selection.

```sql
USE WAREHOUSE TRAINING_WH;
USE DATABASE CBRE_TRAINING_DB;
USE SCHEMA LEARNER_01;
SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();
```

### Step 2 — Inspect and insert the events

Open [References/events.json](References/events.json). Identify the outer array and the `sensors` array in each object. The first `FLATTEN` creates one row per building.

```sql
CREATE OR REPLACE TABLE L06_EVENTS (EVENT_DATA VARIANT);
INSERT INTO L06_EVENTS
SELECT VALUE FROM TABLE(FLATTEN(INPUT => PARSE_JSON($$
[{"property_id": 101, "sensors": [{"type": "temperature", "value": 28}, {"type": "humidity", "value": 65}]},
{"property_id": 102, "sensors": [{"type": "temperature", "value": 32}, {"type": "humidity", "value": 55}]},
{"property_id": 103, "sensors": [{"type": "temperature", "value": 30}, {"type": "humidity", "value": 48}]},
{"property_id": 104, "sensors": [{"type": "temperature", "value": 35}, {"type": "humidity", "value": 72}]}]
$$)));
SELECT EVENT_DATA:property_id::INT AS PROPERTY_ID,
 ARRAY_SIZE(EVENT_DATA:sensors) AS SENSOR_COUNT FROM L06_EVENTS;
```

Expect four buildings with two sensors each. JSON keys are case-sensitive.

### Step 3 — Expand the inner arrays

Use `LATERAL` so that each sensor retains the parent ID. Inspect the types before comparing the numeric values.

```sql
SELECT E.EVENT_DATA:property_id::INT AS PROPERTY_ID,
 S.VALUE:type::STRING AS SENSOR_TYPE, S.VALUE:value::NUMBER AS READING
FROM L06_EVENTS E, LATERAL FLATTEN(INPUT=>E.EVENT_DATA:sensors) S
ORDER BY PROPERTY_ID,SENSOR_TYPE;
```

You should see eight rows, including temperature 28 and humidity 65 at property 101.

### Step 4 — Apply the review rule

Filter by both type and numeric threshold. Predict whether property 103 will appear.

```sql
SELECT E.EVENT_DATA:property_id::INT AS PROPERTY_ID, S.VALUE:value::NUMBER AS TEMP_C
FROM L06_EVENTS E, LATERAL FLATTEN(INPUT=>E.EVENT_DATA:sensors) S
WHERE S.VALUE:type::STRING='temperature' AND S.VALUE:value::NUMBER>30
ORDER BY PROPERTY_ID;
```

### Completion check

Record **102 → 32°C** and **104 → 35°C**. Change `>` to `>=` and confirm that property 103 also appears.

### Troubleshooting and reset

- `NULL` fields usually indicate a mismatched JSON key.
- If you see 16 rows, repeat the create and insert together once.

## Conclusion

You converted four nested events into eight readings and isolated the two temperature exceptions. The same flatten-and-filter pattern applies to other nested operational feeds.

## Reference links

- [FLATTEN](https://docs.snowflake.com/en/sql-reference/functions/flatten)
- [Querying semi-structured data](https://docs.snowflake.com/en/user-guide/querying-semistructured)
- [VARIANT](https://docs.snowflake.com/en/sql-reference/data-types-semistructured)
- Sample events: [References/events.json](References/events.json)
- Lab SQL script: [References/lab.sql](References/lab.sql)
