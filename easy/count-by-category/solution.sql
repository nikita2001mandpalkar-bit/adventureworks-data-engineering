-- Count by Category (Easy) · SQL
-- https://leetdata.ai/problems/count-by-category
-- Accepted on leetdata.ai · 2026-12-11

-- Count the number of products in each category

SELECT
  category,
  count(*) AS product_count
FROM products
GROUP BY category
ORDER BY category;
