# Date Extraction (Easy) · pandas
# https://leetdata.ai/problems/date-extraction
# Accepted on leetdata.ai · 2026-12-13

# Tables are pre-loaded as pandas DataFrames: events
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

# EXTRACT(YEAR ...) and EXTRACT(MONTH ...) live on the .dt accessor
result = events.assign(
    event_year=events["event_date"].dt.year,
    event_month=events["event_date"].dt.month,
)[["event_name", "event_year", "event_month"]]
