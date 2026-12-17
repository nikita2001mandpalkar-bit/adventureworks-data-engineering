-- Revenue by Month (Easy) · SQL
-- https://leetdata.ai/problems/revenue-by-month
-- Accepted on leetdata.ai · 2026-12-11

-- The 'sales' table is pre-loaded.

SELECT
  extract(MONTH from sale_date) AS month,
  sum(amount) AS total_revenue,
  count(*) AS transaction_count
FROM sales
GROUP BY extract(MONTH from sale_date)
ORDER BY month;
