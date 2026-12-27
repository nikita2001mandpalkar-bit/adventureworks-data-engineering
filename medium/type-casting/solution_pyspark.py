# Type Casting (Medium) · PySpark
# https://leetdata.ai/problems/type-casting
# Accepted on leetdata.ai · 2026-12-27

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

raw_sales = session.table("raw_sales")

amount=F.col("amount_str").cast("double")
quantity=F.col("quantity_str").cast("int")


result=raw_sales.select(
  F.col("record_id"),
  amount.alias("amount"),
  quantity.alias("quantity"),
  F.col("rating_str").cast("double").alias("rating"),
  F.round(amount*quantity,2).alias("total")
)

result.show(truncate=False)
