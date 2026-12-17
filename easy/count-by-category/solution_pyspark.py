# Count by Category (Easy) · PySpark
# https://leetdata.ai/problems/count-by-category
# Accepted on leetdata.ai · 2026-12-11

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

products = session.table("products")

result = products.groupBy(
  F.col("category")
).agg(
  F.count("*").alias("product_count")
).orderBy(
  F.col("category")
)

result.show(truncate=False)
