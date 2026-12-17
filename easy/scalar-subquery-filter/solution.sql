-- Scalar Subquery Filter (Easy) · SQL
-- https://leetdata.ai/problems/scalar-subquery-filter
-- Accepted on leetdata.ai · 2026-12-12

-- The 'products' table is pre-loaded.
-- A scalar subquery returns one value: (SELECT MAX(...) FROM ...)

SELECT
  product_id,
  product_name,
  price
FROM products
WHERE price = (select max(price) from products)
ORDER BY product_id;
