-- Above Category Average Spend (Medium) · SQL
-- https://leetdata.ai/problems/above-category-average-spend
-- Accepted on leetdata.ai · 2026-12-13

-- The 'products' table is pre-loaded.
-- Compare each product's price to the average of ITS OWN category.

SELECT
  p.product_id,
  p.product_name,
  p.category,
  p.price
FROM products p
WHERE p.price > (
  SELECT avg(p2.price)
  FROM products p2
  WHERE p2.category=p.category
)
ORDER BY p.category, p.product_id;
