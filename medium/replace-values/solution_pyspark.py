# Replace Values (Medium) · PySpark
# https://leetdata.ai/problems/replace-values
# Accepted on leetdata.ai · 2026-12-22

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

contact_list = session.table("contact_list")

result = contact_list.select(
  F.col("contact_id"),
  F.col("name"),
  F.regexp_replace(F.col("phone"),'[^0-9]',"").alias("phone"),
  F.regexp_replace(F.col("email"),"mailto:","").alias("email")
)
