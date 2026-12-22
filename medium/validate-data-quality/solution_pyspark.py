# Validate Data Quality (Medium) · PySpark
# https://leetdata.ai/problems/validate-data-quality
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

transactions = session.table("transactions")

result=transactions.withColumn(
  "is_valid",
  F.when(
    (F.col("price")>0) &
    (F.col("quantity")>0) &
    (F.col("transaction_date")<='2024-12-31') &
    (F.trim(F.col("product_name"))!='') & 
    (F.trim(F.col("product_name")).isNotNull()),"TRUE"
  ).otherwise("False")
).select(
  F.col("transaction_id"),
  F.col("product_name"),
  F.col("price"),
  F.col("quantity"),
  F.col("transaction_date"),
  F.col("is_valid")
).orderBy(
  F.col("transaction_id").asc()
)
