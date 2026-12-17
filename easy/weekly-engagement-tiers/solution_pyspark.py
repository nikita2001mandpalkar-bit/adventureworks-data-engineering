# Weekly Engagement Tiers (Easy) · PySpark
# https://leetdata.ai/problems/weekly-engagement-tiers
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Tip: chain F.when(...).when(...).otherwise(...) to build the tier column.

events = session.table("events")

per_user = events.groupBy("user_id").agg(F.count("*").alias("user_count"))

result = per_user.withColumn(
  'tier',
  F.when(F.col("user_count")>=10,'power')
  .when(F.col("user_count")>=3,'casual')
  .otherwise('light')
).select(
  'tier',
  'user_count'
).orderBy(
  F.col('tier').asc()
)

result=result.groupBy("tier").agg(F.count("*").alias("user_count"))
