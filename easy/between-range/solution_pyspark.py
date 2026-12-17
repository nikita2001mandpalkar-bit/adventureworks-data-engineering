# Between Range (Easy) · PySpark
# https://leetdata.ai/problems/between-range
# Accepted on leetdata.ai · 2026-12-11

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

transactions = session.table("transactions")

result = transactions.filter(
  F.col('amount').between(100,300)
).orderBy(F.col('amount'))

result.show(truncate=False)
