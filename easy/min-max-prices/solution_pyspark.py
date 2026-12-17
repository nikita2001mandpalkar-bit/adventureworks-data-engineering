# Min and Max Prices (Easy) · PySpark
# https://leetdata.ai/problems/min-max-prices
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

products = session.table("products")

result = products.groupBy(
  F.col("category")
).agg(
  F.min("price").alias("min_price"),
  F.max("price").alias("max_price")
)
