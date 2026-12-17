-- Sort Products (Easy) · SQL
-- https://leetdata.ai/problems/sort-products
-- Accepted on leetdata.ai · 2026-12-14

-- The 'products' table is pre-loaded.

SELECT
  name,
  category,
  price
FROM products
ORDER BY category,price desc;
