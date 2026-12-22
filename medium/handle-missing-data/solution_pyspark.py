# Handle Missing Data (Medium) · PySpark
# https://leetdata.ai/problems/handle-missing-data
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

employee_records = session.table("employee_records")

result = employee_records.filter(
      F.col("hire_date").isNotNull()
).select(
  F.col("emp_id"),
  F.col("name"),
  F.coalesce(F.col("department"),F.lit("Unassigned")).alias("department"),
  F.coalesce(F.col("salary"),F.lit(0)).alias("salary"),
  F.col("hire_date"),
  F.coalesce(F.col("performance_rating"),F.lit(3)).alias("performance_rating")
)
