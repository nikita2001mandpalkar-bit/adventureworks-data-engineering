# Trim Whitespace (Medium) · PySpark
# https://leetdata.ai/problems/trim-whitespace
# Accepted on leetdata.ai · 2026-12-27

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

contacts = session.table("contacts")

result = contacts.select(
  F.col("contact_id"),
  F.trim(F.col("first_name")).alias("first_name"),
  F.trim(F.col("last_name")).alias("last_name"),
  F.trim(F.col("email")).alias("email"),
  F.trim(F.col("phone")).alias("phone")
)


result.show(truncate=False)
