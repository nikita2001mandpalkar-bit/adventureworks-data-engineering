-- Case When Labels (Easy) · SQL
-- https://leetdata.ai/problems/case-when-labels
-- Accepted on leetdata.ai · 2026-12-11

-- The 'students' table is pre-loaded.

SELECT
  name,
  score,
  CASE
    WHEN score>=90 THEN 'A'
    when score>=80 then 'B'
    when score>=70 then 'C'
    when score>=60 then 'D'
    else 'F'
  END AS grade
FROM students;
