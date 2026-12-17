# Limit Top Results (Easy) · PySpark
# https://leetdata.ai/problems/limit-top-results
# Accepted on leetdata.ai · 2026-12-14

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

scores = session.table("scores")

result = scores.select(
  'player_name',
  'score'
).orderBy(F.col('score').desc()).limit(5)
