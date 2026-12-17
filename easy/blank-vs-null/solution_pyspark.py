# Blank vs NULL (Easy) · PySpark
# https://leetdata.ai/problems/blank-vs-null
# Accepted on leetdata.ai · 2026-12-11

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Tip: chain F.when(...).when(...).otherwise(...); F.trim strips spaces.

feedback = session.table("feedback")

result = feedback.select(
  F.col("comment_id"),
  F.when(F.col("comments").isNull(),"missing")
    .when(F.trim(F.col("comments"))=='',"blank")
    .otherwise("has_text").alias("comment_class")
)

result.show(truncate=False)
