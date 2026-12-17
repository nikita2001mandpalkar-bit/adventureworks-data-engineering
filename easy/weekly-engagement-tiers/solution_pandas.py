# Weekly Engagement Tiers (Easy) · pandas
# https://leetdata.ai/problems/weekly-engagement-tiers
# Accepted on leetdata.ai · 2026-12-14

# Tables are pre-loaded as pandas DataFrames: events
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

per_user = events.groupby("user_id", as_index=False).agg(event_count=("event_id", "size"))
tier = np.select(
    [per_user["event_count"] >= 10, per_user["event_count"] >= 3],
    ["power","casual"],
    default="light",
)
result = per_user.assign(tier=tier).groupby("tier", as_index=False).agg(
    user_count=("user_id", "size")
)
