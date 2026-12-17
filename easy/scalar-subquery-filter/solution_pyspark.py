# Scalar Subquery Filter (Easy) · PySpark
# https://leetdata.ai/problems/scalar-subquery-filter
# Accepted on leetdata.ai · 2026-12-12

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Tip: aggregate the max price into a one-row DataFrame, crossJoin it onto
# every product row, then filter where the two prices match.

products = session.table("products")

max_price = products.agg(F.max("price").alias("max_price"))

result=products.crossJoin(max_price)

result=result.filter(
  F.col("price")==F.col("max_price")
).select(
  "product_id",
  "product_name",
  "price"
).orderBy(
  "product_id"
)
