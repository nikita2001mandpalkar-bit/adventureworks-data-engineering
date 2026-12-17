# Union Datasets (Easy) · PySpark
# https://leetdata.ai/problems/union-datasets
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

online = session.table("online_orders").withColumn('source',F.lit("online"))
store = session.table("store_orders").withColumn('source',F.lit("store"))

result = online.unionByName(store)
