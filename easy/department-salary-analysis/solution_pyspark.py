# Department Salary Analysis (Easy) · PySpark
# https://leetdata.ai/problems/department-salary-analysis
# Accepted on leetdata.ai · 2026-12-11

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

employees = session.table("employees")

result = employees.groupBy(
  F.col("department")
).agg(
  F.count("*").alias("headcount"),
  F.avg("salary").alias("avg_salary"),
  F.max("salary").alias("max_salary")
).orderBy(
  F.col("department")
)


result.show(truncate=False)
