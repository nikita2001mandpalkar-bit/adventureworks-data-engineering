# Clamp Percent Scores (Easy) · PySpark
# https://leetdata.ai/problems/clamp-percent-scores
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Tip: F.least(F.greatest(col, F.lit(0)), F.lit(100)).

scores = session.table("scores")

result = scores.withColumn(
  "clamped_pct",F.least(F.greatest(F.col("raw_pct"),F.lit(0)),F.lit(100))
).withColumn(
  "was_clamped",
  F.when((F.col("raw_pct")<0) | (F.col("raw_pct")>100),1).otherwise(0)
)
