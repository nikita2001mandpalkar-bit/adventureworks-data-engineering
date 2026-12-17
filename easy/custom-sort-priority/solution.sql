-- Custom Sort Priority (Easy) · SQL
-- https://leetdata.ai/problems/custom-sort-priority
-- Accepted on leetdata.ai · 2026-12-14

-- The 'tickets' table is pre-loaded.
-- A CASE gives each priority its business rank; sort by it.

SELECT
  ticket_id,
  priority,
  CASE priority
    WHEN 'critical' THEN 1
    WHEN 'high' THEN 2 
    WHEN 'medium' THEN 3 
    ELSE 4
  END AS sort_rank
FROM tickets
ORDER BY sort_rank, ticket_id;
