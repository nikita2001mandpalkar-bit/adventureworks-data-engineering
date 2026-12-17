-- The NOT IN + NULL Trap (Hard) · SQL
-- https://leetdata.ai/problems/not-in-null-trap
-- Accepted on leetdata.ai · 2026-11-25

-- The 'customers' and 'orders' tables are pre-loaded.
-- Careful: this naive version returns ZERO rows, because orders.customer_id contains NULLs:
--   ... WHERE c.customer_id NOT IN (SELECT customer_id FROM orders)

SELECT
  c.customer_id,
  c.customer_name
FROM customers c
left join orders o 
on c.customer_id=o.customer_id
where o.customer_id is null
ORDER BY c.customer_id;
