-- Weekly Engagement Tiers (Easy) · SQL
-- https://leetdata.ai/problems/weekly-engagement-tiers
-- Accepted on leetdata.ai · 2026-12-14

-- The 'events' table is pre-loaded.
-- Per-user counts first, then CASE the count into a tier, then count users.

WITH per_user AS (
  SELECT user_id, COUNT(*) AS event_count
  FROM events
  GROUP BY user_id
)
SELECT
  CASE
    WHEN event_count>=10 THEN 'power'
    WHEN event_count between 3 and 9 THEN 'casual'
    ELSE 'light'
  END AS tier,
  COUNT(*) AS user_count
FROM per_user
GROUP BY tier
ORDER BY tier;
