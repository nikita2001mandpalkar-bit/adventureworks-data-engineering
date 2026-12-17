-- Event Duration (Medium) · SQL
-- https://leetdata.ai/problems/event-duration
-- Accepted on leetdata.ai · 2026-12-17

-- The 'session_events' table is pre-loaded.

SELECT
  session_id,
  user_id,
  min(cast(event_date as date)) AS start_date,
  max(cast(event_date as date)) AS end_date,
  max(cast(event_date as date))- min(cast(event_date as date)) AS duration_days
FROM session_events
GROUP BY session_id, user_id
ORDER BY session_id;
