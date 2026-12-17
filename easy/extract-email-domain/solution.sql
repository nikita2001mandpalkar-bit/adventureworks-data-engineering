-- Extract Email Domain (Easy) · SQL
-- https://leetdata.ai/problems/extract-email-domain
-- Accepted on leetdata.ai · 2026-12-14

-- The 'users' table is pre-loaded.
-- Tip: split_part(email, '@', 2) returns everything after the '@'.

SELECT
  split_part(email,'@',2) AS domain,
  count(*) AS user_count
FROM users
GROUP BY split_part(email,'@',2)
ORDER BY user_count DESC, domain;
