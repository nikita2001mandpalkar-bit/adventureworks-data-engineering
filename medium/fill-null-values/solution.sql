-- Fill Null Values (Medium) · SQL
-- https://leetdata.ai/problems/fill-null-values
-- Accepted on leetdata.ai · 2026-12-22

-- The 'products' table is pre-loaded.
-- Replace NULLs with default values using COALESCE.

SELECT
  product_id,
  name,
  coalesce(category,'Uncategorized') AS category,
  coalesce(price,0) AS price,
  coalesce(discount,0) AS discount
FROM products;
