# Daily Active Users (Medium) · PySpark
# https://leetdata.ai/problems/daily-active-users
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

events = session.table("events")

result = events.groupBy(
  F.col("event_date")
).agg(
  F.countDistinct("user_id").alias("active_users")
).orderBy(
  F.col("event_date").asc()
)
