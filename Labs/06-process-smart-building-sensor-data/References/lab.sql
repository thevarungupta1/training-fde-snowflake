-- Lab 06 | Process Smart Building Sensor Data
-- Follow README.md. Replace LEARNER_01 with your assigned schema.
-- Run one statement at a time.

-- Step 1 | Check your working context
USE WAREHOUSE TRAINING_WH;
USE DATABASE CBRE_TRAINING_DB;
USE SCHEMA LEARNER_01;
SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();

-- Step 2 | Inspect and insert the events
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

-- Step 3 | Expand the inner arrays
SELECT E.EVENT_DATA:property_id::INT AS PROPERTY_ID,
 S.VALUE:type::STRING AS SENSOR_TYPE, S.VALUE:value::NUMBER AS READING
FROM L06_EVENTS E, LATERAL FLATTEN(INPUT=>E.EVENT_DATA:sensors) S
ORDER BY PROPERTY_ID,SENSOR_TYPE;

-- Step 4 | Apply the review rule
SELECT E.EVENT_DATA:property_id::INT AS PROPERTY_ID, S.VALUE:value::NUMBER AS TEMP_C
FROM L06_EVENTS E, LATERAL FLATTEN(INPUT=>E.EVENT_DATA:sensors) S
WHERE S.VALUE:type::STRING='temperature' AND S.VALUE:value::NUMBER>30
ORDER BY PROPERTY_ID;
