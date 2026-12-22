-- Bool Flags to Categories (Easy) · SQL
-- https://leetdata.ai/problems/bool-flags-to-categories
-- Accepted on leetdata.ai · 2026-12-22

-- The 'sessions' table is pre-loaded.
-- Fold the three one-hot flags into one device_type column, then count.
-- Boolean columns are conditions all by themselves: WHEN is_mobile THEN ...

SELECT
  CASE
    WHEN is_mobile='true' THEN 'mobile'
    WHEN is_desktop='true' THEN 'desktop'
    WHEN is_tablet='true' THEN 'tablet'
  END AS device_type,
  COUNT(*) AS session_count
FROM sessions
GROUP BY device_type
ORDER BY device_type;
