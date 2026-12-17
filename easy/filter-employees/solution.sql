-- Filter Employees (Easy) · SQL
-- https://leetdata.ai/problems/filter-employees
-- Accepted on leetdata.ai · 2026-12-13

-- The 'employees' table is pre-loaded.

SELECT
  name,
  department,
  salary
FROM employees
WHERE salary>75000;
