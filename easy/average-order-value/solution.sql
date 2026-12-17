-- Average Order Value (Easy) · SQL
-- https://leetdata.ai/problems/average-order-value
-- Accepted on leetdata.ai · 2026-12-11

-- Calculate the average order amount per customer

SELECT
  customer_id,
  round(avg(amount),2) AS avg_amount
FROM orders
GROUP BY customer_id
ORDER BY customer_id;
