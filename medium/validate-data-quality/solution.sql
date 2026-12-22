-- Validate Data Quality (Medium) · SQL
-- https://leetdata.ai/problems/validate-data-quality
-- Accepted on leetdata.ai · 2026-12-22

-- The 'transactions' table is pre-loaded.
-- Add an is_valid flag based on data quality rules.

SELECT
  transaction_id,
  product_name,
  price,
  quantity,
  transaction_date,
  CASE
    WHEN price>0 and quantity>0 and transaction_date<='2024-12-31' and trim(product_name)<> '' THEN TRUE
    ELSE FALSE
  END AS is_valid
FROM transactions;
