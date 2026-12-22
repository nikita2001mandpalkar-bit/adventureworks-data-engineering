# Bool Flags to Categories (Easy) · PySpark
# https://leetdata.ai/problems/bool-flags-to-categories
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Tip: boolean columns are already conditions — F.when(F.col("is_mobile"), ...).

sessions = session.table("sessions")

result = sessions.withColumn(
  "device_type",
  F.when(F.col("is_mobile"),'mobile')
    .when(F.col("is_desktop"),'desktop')
    .when(F.col("is_tablet"),'tablet')
).groupBy(
  F.col("device_type")
).agg(
  F.count("*").alias("session_count")
)
