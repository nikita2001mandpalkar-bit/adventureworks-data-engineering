# String Functions (Easy) · PySpark
# https://leetdata.ai/problems/string-functions
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

users = session.table("users")

result = users.select(
  F.upper("username").alias("username_upper"),
  F.lower("email").alias("email_lower"),
  F.length("username").alias("username_length")
)
