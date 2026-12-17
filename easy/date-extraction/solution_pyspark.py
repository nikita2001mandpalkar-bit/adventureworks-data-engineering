# Date Extraction (Easy) · PySpark
# https://leetdata.ai/problems/date-extraction
# Accepted on leetdata.ai · 2026-12-13

# session: DuckDBSession (SQLFrame-compatible)
# F: pyspark.sql.functions
# Assign your result to 'result' (a DataFrame)
# Note: .collect() and .toPandas() are blocked

events = session.table("events")

result = events.withColumn("event_year",F.year("event_date")).withColumn("event_month",F.month("event_date")).select('event_name','event_year','event_month')

result.show(truncate=False)
