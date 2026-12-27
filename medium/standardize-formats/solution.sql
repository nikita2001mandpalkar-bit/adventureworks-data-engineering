-- Standardize Formats (Medium) · SQL
-- https://leetdata.ai/problems/standardize-formats
-- Accepted on leetdata.ai · 2026-12-27

-- The 'addresses' table is pre-loaded.
-- Standardize state names to 2-letter uppercase codes.

SELECT
  address_id,
  name,
  city,
  CASE
    WHEN state in('California','california','calif','CA') THEN 'CA'
    WHEN state in('New York','new york','NY','ny') THEN 'NY'
    WHEN state in('Texas','texas','Tex','TX') THEN 'TX'
    WHEN state in('Florida','florida','Fla','FL') THEN 'FL'
    WHEN state in('Washington','washington','WA','wa') THEN 'WA'
  END AS state
FROM addresses;
