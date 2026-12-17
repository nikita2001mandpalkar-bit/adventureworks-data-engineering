# Arithmetic Columns (Easy) · PySpark
# https://leetdata.ai/problems/arithmetic-columns
# Accepted on leetdata.ai · 2026-12-13

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

sales = session.table("sales")

result = sales.select(
  "product_name",
  "revenue",
  "cost",
  (F.col("revenue")-F.col("cost")).alias("profit"),
  F.round(
    (F.col("revenue")-F.col("cost"))/F.col("revenue")*100,2
  ).alias("margin_pct")
)

result.show(truncate=False)
