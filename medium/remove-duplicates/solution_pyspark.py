# Remove Duplicates (Medium) · PySpark
# https://leetdata.ai/problems/remove-duplicates
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

orders = session.table("orders")

window_spec = Window.partitionBy(
  "customer_name",
  "product",
  "quantity",
  "order_date"
).orderBy(
  F.col("order_id").asc()
)

result=(
  orders.withColumn(
    "rnk",F.row_number().over(window_spec)
  ).filter(
    F.col("rnk")==1
  ).drop("rnk").orderBy(
    F.col("order_id").asc()
  )
)
