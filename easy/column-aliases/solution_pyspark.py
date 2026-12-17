# Column Aliases (Easy) · PySpark
# https://leetdata.ai/problems/column-aliases
# Accepted on leetdata.ai · 2026-12-11

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

inventory = session.table("inventory")

result = inventory.select(
  F.col('item_name').alias('product'),
  F.col('unit_price').alias('price_per_unit'),
  F.col('quantity_in_stock').alias('stock')
)

result.show(truncate=False)
