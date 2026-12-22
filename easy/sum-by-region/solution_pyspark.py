# Sum by Region (Easy) · PySpark
# https://leetdata.ai/problems/sum-by-region
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

sales = session.table("sales")

result = (
  sales
  .groupBy(F.col("region")).agg(F.sum(F.col("amount")).alias("total_sales"))
)
