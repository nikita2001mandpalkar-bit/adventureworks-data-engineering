# Custom Sort Priority (Easy) · PySpark
# https://leetdata.ai/problems/custom-sort-priority
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked
# Tip: chained F.when(...) calls build the mapping.

tickets = session.table("tickets")

result = tickets.withColumn(
  'sort_rank',
  F.when(F.col("priority")=='critical',1)
  .when(F.col("priority")=='high',2)
  .when(F.col("priority")=='medium',3)
  .otherwise(4)
).orderBy(
  F.col('sort_rank').asc(),
  F.col('ticket_id').asc()
)
