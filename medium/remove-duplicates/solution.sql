-- Remove Duplicates (Medium) · SQL
-- https://leetdata.ai/problems/remove-duplicates
-- Accepted on leetdata.ai · 2026-12-22

-- The 'orders' table is pre-loaded.
-- Remove duplicates keeping the row with the smallest order_id.
with cte as(
select 
  order_id,
  customer_name,
  product,
  quantity,
  order_date,
  row_number() over(
    partition by customer_name,product,quantity,order_date
    order by order_id 
  ) as rnk
from orders
)
select 
  order_id,
  customer_name,
  product,
  quantity,
  order_date
from cte 
where rnk=1
