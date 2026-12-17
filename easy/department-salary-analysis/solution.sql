-- Department Salary Analysis (Easy) · SQL
-- https://leetdata.ai/problems/department-salary-analysis
-- Accepted on leetdata.ai · 2026-12-11

-- The 'employees' table is pre-loaded.

SELECT
  department,
  count(*) AS headcount,
  round(avg(salary),2) AS avg_salary,
  max(salary) AS max_salary
FROM employees
GROUP BY department
ORDER BY department;
