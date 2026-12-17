# Average Order Value (Easy) · PySpark
# https://leetdata.ai/problems/average-order-value
# Accepted on leetdata.ai · 2026-12-11

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

orders = session.table("orders")

result = orders.groupBy(
  F.col("customer_id")
).agg(
  F.avg("amount").alias("avg_amount")
).orderBy(
  F.col("customer_id")
)

result.show(truncate=False)
