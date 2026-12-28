# Lab 09 — Transform Property Data with Snowpark
# Replace LEARNER_01 with your assigned schema before you run this file.
# Workspaces runs the entire file. Comment out later sections for the first pass.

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
