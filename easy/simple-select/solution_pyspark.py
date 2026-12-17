# Simple Select (Easy) · PySpark
# https://leetdata.ai/problems/simple-select
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

students = session.table("students")

result = students.select(
  'first_name',
  'last_name',
  'major'
)
