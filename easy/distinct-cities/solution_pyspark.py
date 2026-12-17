# Distinct Cities (Easy) · PySpark
# https://leetdata.ai/problems/distinct-cities
# Accepted on leetdata.ai · 2026-12-13

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

orders = session.table("orders")

result = orders.select(
    "city"
).dropDuplicates(F.col("city"))


result.show(truncate=False)
