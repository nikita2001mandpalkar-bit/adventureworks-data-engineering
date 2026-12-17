-- Limit Top Results (Easy) · SQL
-- https://leetdata.ai/problems/limit-top-results
-- Accepted on leetdata.ai · 2026-12-14

-- The 'scores' table is pre-loaded.

SELECT
  player_name,
  score
FROM scores
ORDER BY score desc
LIMIT 5;
