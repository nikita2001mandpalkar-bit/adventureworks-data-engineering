# Null-Safe Aggregation (Easy) · PySpark
# https://leetdata.ai/problems/null-safe-aggregation
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Tip: F.count("rating") skips NULLs; F.count(F.lit(1)) counts every row.

reviews = session.table("reviews")

result = reviews.groupBy(F.col("product_id")).agg(
  F.round(F.avg(F.col("rating")),2).alias("avg_rating"),
  F.sum(
    F.when(F.col("rating").isNotNull(),1).otherwise(0)
  ).alias("rated_count"),
  F.sum(
    F.when(F.col("rating").isNull(),1).otherwise(0)
  ).alias("missing_count")
)
