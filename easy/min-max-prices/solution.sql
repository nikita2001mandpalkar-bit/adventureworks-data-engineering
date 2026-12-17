-- Min and Max Prices (Easy) · SQL
-- https://leetdata.ai/problems/min-max-prices
-- Accepted on leetdata.ai · 2026-12-14

-- Find the min and max price per category

SELECT
  category,
  min(price) AS min_price,
  max(price) AS max_price
FROM products
GROUP BY category
ORDER BY category;
