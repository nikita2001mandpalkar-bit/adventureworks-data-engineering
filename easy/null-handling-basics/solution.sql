-- Null Handling Basics (Easy) · SQL
-- https://leetdata.ai/problems/null-handling-basics
-- Accepted on leetdata.ai · 2026-12-09

-- The 'contacts' table is pre-loaded.

SELECT
  name,
  coalesce(email,'no-email@placeholder.com') AS email,
  phone
FROM contacts
WHERE phone is not null;
