# Days Since Last Activity (Medium) · PySpark
# https://leetdata.ai/problems/days-since-last-activity
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Reference date: 2024-04-01

actions = session.table("user_actions")

result = actions.groupBy(
  F.col("user_id")
).agg(
  F.max(F.col("action_date")).alias("last_activity_date")
).withColumn(
  "days_inactive",
  F.datediff(
    F.lit("2024-04-01"),
    F.col("last_activity_date")
  )
).select(
  F.col("user_id"),
  F.col("last_activity_date"),
  F.col("days_inactive")
)
