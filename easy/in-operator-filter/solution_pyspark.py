# In Operator Filter (Easy) · PySpark
# https://leetdata.ai/problems/in-operator-filter
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

employees = session.table("employees")

result = employees.filter(
  F.col('department').isin('Engineering','Marketing','Finance')
)

result.show(truncate=False)
