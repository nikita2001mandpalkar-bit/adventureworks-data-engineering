-- String Functions (Easy) · SQL
-- https://leetdata.ai/problems/string-functions
-- Accepted on leetdata.ai · 2026-12-14

-- The 'users' table is pre-loaded.

SELECT
  upper(username) AS username_upper,
  lower(email) AS email_lower,
  length(username) AS username_length
FROM users;
