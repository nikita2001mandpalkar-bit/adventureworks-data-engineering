-- Replace Values (Medium) · SQL
-- https://leetdata.ai/problems/replace-values
-- Accepted on leetdata.ai · 2026-12-22

-- The 'contact_list' table is pre-loaded.
-- Clean phone numbers and email addresses.

SELECT
  contact_id,
  name,
  regexp_replace(phone,'[^0-9]','','g') AS phone,
  replace(email,'mailto:','') AS email
FROM contact_list;
