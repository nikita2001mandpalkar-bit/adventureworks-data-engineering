-- Like Pattern Match (Easy) · SQL
-- https://leetdata.ai/problems/like-pattern-match
-- Accepted on leetdata.ai · 2026-12-14

-- The 'products' table is pre-loaded.

SELECT
  product_name,
  price
FROM products
WHERE product_name like'Wireless%'
ORDER BY product_name;
