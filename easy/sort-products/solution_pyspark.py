# Sort Products (Easy) · PySpark
# https://leetdata.ai/problems/sort-products
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

products = session.table("products")

result = products.select(
  'name','category','price'
).orderBy(
  F.col('category').asc(),
  F.col('price').desc()
)
