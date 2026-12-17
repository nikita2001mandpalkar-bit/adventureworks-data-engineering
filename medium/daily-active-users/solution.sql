-- Daily Active Users (Medium) · SQL
-- https://leetdata.ai/problems/daily-active-users
-- Accepted on leetdata.ai · 2026-12-14

-- The 'events' table is pre-loaded.

SELECT
  event_date,
  count(distinct user_id) AS active_users
FROM events
GROUP BY event_date
ORDER BY event_date;
