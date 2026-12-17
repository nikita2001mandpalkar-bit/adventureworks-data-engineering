-- QUALIFY: First Purchase (Easy) · SQL
-- https://leetdata.ai/problems/qualify-first-purchase
-- Accepted on leetdata.ai · 2026-12-12

-- The 'purchases' table is pre-loaded.
-- QUALIFY filters on window results the way HAVING filters on aggregates.

SELECT
  customer_id,
  purchase_time,
  amount,
  row_number() over(
    partition by customer_id 
    order by purchase_time
  ) as rn
FROM purchases
QUALIFY rn = 1
ORDER BY customer_id;
