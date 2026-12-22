-- Coalesce Fallback Chain (Easy) · SQL
-- https://leetdata.ai/problems/coalesce-fallback-chain
-- Accepted on leetdata.ai · 2026-12-22

-- The 'customers' table is pre-loaded.
-- Priority: mobile_phone > home_phone > work_phone > 'unknown'.
-- One function call handles the whole fallback chain.

SELECT
  customer_id,
  coalesce(mobile_phone,home_phone,work_phone,'unknown') AS contact_number
FROM customers
ORDER BY customer_id;
