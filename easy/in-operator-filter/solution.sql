-- In Operator Filter (Easy) · SQL
-- https://leetdata.ai/problems/in-operator-filter
-- Accepted on leetdata.ai · 2026-12-14

-- The 'employees' table is pre-loaded.

SELECT
  name,
  department,
  salary
FROM employees
WHERE department in(
 'Engineering',
 'Marketing',
 'Finance'
)
ORDER BY name;
