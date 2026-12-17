# Revenue by Month (Easy) · PySpark
# https://leetdata.ai/problems/revenue-by-month
# Accepted on leetdata.ai · 2026-12-11

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

sales = session.table("sales")

result = sales.groupBy(
  F.month(F.col("sale_date")).alias("month")
).agg(
  F.sum("amount").alias("total_revenue"),
  F.count("*").alias("transaction_count")
).orderBy(
  F.col("month")
)

result.show(truncate=False)
