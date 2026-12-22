-- Days Since Last Activity (Medium) · SQL
-- https://leetdata.ai/problems/days-since-last-activity
-- Accepted on leetdata.ai · 2026-12-22

-- The 'user_actions' table is pre-loaded.
-- Reference date: 2024-04-01

SELECT
  user_id,
  MAX(action_date) AS last_activity_date,
  cast('2024-04-01' as date)-cast(MAX(action_date) as date) as days_inactive
FROM user_actions
GROUP BY user_id
ORDER BY days_inactive DESC;
