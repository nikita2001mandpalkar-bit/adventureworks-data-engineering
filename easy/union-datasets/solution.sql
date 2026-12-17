-- Union Datasets (Easy) · SQL
-- https://leetdata.ai/problems/union-datasets
-- Accepted on leetdata.ai · 2026-12-14

-- The 'online_orders' and 'store_orders' tables are pre-loaded.

SELECT
  customer_name,
  amount,
  order_date,
  'Online' AS source
FROM online_orders

UNION ALL

SELECT
  customer_name,
  amount,
  order_date,
  'Store' AS source
FROM store_orders

ORDER BY order_date;
