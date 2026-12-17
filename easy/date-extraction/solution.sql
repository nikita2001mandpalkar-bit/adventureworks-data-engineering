-- Date Extraction (Easy) · SQL
-- https://leetdata.ai/problems/date-extraction
-- Accepted on leetdata.ai · 2026-12-13

-- The 'events' table is pre-loaded.

SELECT
  event_name,
  extract(year from event_date) AS event_year,
  extract(month from event_date) AS event_month
FROM events;
