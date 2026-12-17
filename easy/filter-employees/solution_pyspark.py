# Filter Employees (Easy) · PySpark
# https://leetdata.ai/problems/filter-employees
# Accepted on leetdata.ai · 2026-12-13

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

employees = session.table("employees")

result = employees.filter(
  F.col("salary")>75000
).select(
  'name',
  'department',
  'salary'
)
