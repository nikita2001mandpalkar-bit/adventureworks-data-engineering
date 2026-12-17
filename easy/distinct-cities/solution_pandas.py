# Distinct Cities (Easy) · pandas
# https://leetdata.ai/problems/distinct-cities
# Accepted on leetdata.ai · 2026-12-13

# Tables are pre-loaded as pandas DataFrames: orders
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

# DISTINCT = drop duplicate rows
result = orders.sort_values("city").drop_duplicates(
    subset=["city"]
)
