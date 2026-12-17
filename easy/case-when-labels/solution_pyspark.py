# Case When Labels (Easy) · PySpark
# https://leetdata.ai/problems/case-when-labels
# Accepted on leetdata.ai · 2026-12-11

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked


students = session.table("students")

result = students.withColumn(
  'grade',
  F.when(F.col('score')>=90,'A')
  .when(F.col('score')>=80,'B')
  .when(F.col('score')>=70,'C')
  .when(F.col('score')>=60,'D')
  .otherwise('F') 
)

result.show(truncate=False)
