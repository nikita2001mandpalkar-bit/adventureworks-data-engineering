# Coalesce Fallback Chain (Easy) · PySpark
# https://leetdata.ai/problems/coalesce-fallback-chain
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Tip: F.coalesce takes any number of columns; F.lit() wraps a constant.

customers = session.table("customers")

result = customers.select(
  F.col("customer_id"),
  F.coalesce(F.col("mobile_phone"),F.col("home_phone"),F.col("work_phone"),F.lit("unknown")).alias("contact_number")
)
