# Event Duration (Medium) · pandas
# https://leetdata.ai/problems/event-duration
# Accepted on leetdata.ai · 2026-12-17

# Tables are pre-loaded as pandas DataFrames: session_events
# pd (pandas) and np (numpy) are available
# Assign your result DataFrame to 'result'

marked = session_events.assign(
    start_d=session_events["event_date"].where(session_events["event_type"] == "start"),
    end_d=session_events["event_date"].where(session_events["event_type"] == "end"),
)
result = marked.groupby(["session_id", "user_id"], as_index=False).agg(
    start_date=(("start_d", "min")), end_date=(("end_d", "max"))
)
result["duration_days"] = (pd.to_datetime(result["end_date"])-pd.to_datetime(result["start_date"])).dt.days
