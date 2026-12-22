-- Null-Safe Aggregation (Easy) · SQL
-- https://leetdata.ai/problems/null-safe-aggregation
-- Accepted on leetdata.ai · 2026-12-22

-- The 'reviews' table is pre-loaded. rating contains NULLs.
-- Careful: COUNT(*) and COUNT(rating) are NOT the same thing here.

SELECT
  product_id,
  round(coalesce(avg(rating),NULL),2) AS avg_rating,
  count(
    case when rating is not null then 1 end 
  ) AS rated_count,
  count(
    case when rating is null then 1 end
  ) AS missing_count
FROM reviews
GROUP BY product_id
ORDER BY product_id;
