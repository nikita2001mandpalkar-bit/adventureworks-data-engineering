# Daily Active Users (Medium) · pandas
# https://leetdata.ai/problems/daily-active-users
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: events
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

result = events.groupby("event_date", as_index=False).agg(active_users=("user_id", "nunique"))
