# Fill Null Values (Medium) · PySpark
# https://leetdata.ai/problems/fill-null-values
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

products = session.table("products")

result = products.select(
  F.col("product_id"),
  F.col("name"),
  F.coalesce(F.col("category"),F.lit("Uncategorized")).alias("category"),
  F.coalesce(F.col("price"),F.lit(0)).alias("price"),
  F.coalesce(F.col("discount"),F.lit(0)).alias("discount")
).orderBy(
  F.col("product_id").asc()
)
