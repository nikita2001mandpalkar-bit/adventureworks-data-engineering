-- Type Casting (Medium) · SQL
-- https://leetdata.ai/problems/type-casting
-- Accepted on leetdata.ai · 2026-12-27

-- The 'raw_sales' table is pre-loaded.
-- Cast string columns to proper types and compute total.

WITH Convert AS
(
SELECT
  record_id,
  CAST(amount_str AS DOUBLE) AS amount,
  CAST(quantity_str AS INT) AS quantity,
  CAST(rating_str AS DOUBLE) AS rating,
FROM raw_sales
)
select 
  record_id,
  amount,
  quantity,
  rating,
  round(amount*quantity,2) as total
from Convert
order by record_id
