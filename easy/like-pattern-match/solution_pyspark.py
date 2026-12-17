# Like Pattern Match (Easy) · PySpark
# https://leetdata.ai/problems/like-pattern-match
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

products = session.table("products")

result = products.filter(
  F.col("product_name").like("Wireless%")
).select(
  'product_name',
  'price'
)
