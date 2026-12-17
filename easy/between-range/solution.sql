-- Between Range (Easy) · SQL
-- https://leetdata.ai/problems/between-range
-- Accepted on leetdata.ai · 2026-12-11

-- The 'transactions' table is pre-loaded.

SELECT
  customer,
  amount,
  category
FROM transactions
WHERE amount between 100 and 300
ORDER BY amount;
