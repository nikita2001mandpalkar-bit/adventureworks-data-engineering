-- Trim Whitespace (Medium) · SQL
-- https://leetdata.ai/problems/trim-whitespace
-- Accepted on leetdata.ai · 2026-12-27

-- The 'contacts' table is pre-loaded.
-- Remove leading/trailing whitespace from all text columns.

SELECT
  contact_id,
  trim(first_name) AS first_name,
  trim(last_name) AS last_name,
  trim(email) AS email,
  trim(phone) AS phone
FROM contacts;
