-- Handle Missing Data (Medium) · SQL
-- https://leetdata.ai/problems/handle-missing-data
-- Accepted on leetdata.ai · 2026-12-22

-- The 'employee_records' table is pre-loaded.
-- Apply multiple NULL-handling strategies.

SELECT
  emp_id,
  name,
  coalesce(department,'Unassigned') AS department,
  coalesce(salary,0) AS salary,
  hire_date,
  coalesce(performance_rating,3) AS performance_rating
FROM employee_records
WHERE hire_date is not null;
