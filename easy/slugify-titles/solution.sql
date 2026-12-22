-- Slugify Article Titles (Easy) · SQL
-- https://leetdata.ai/problems/slugify-titles
-- Accepted on leetdata.ai · 2026-12-22

-- The 'articles' table is pre-loaded.
-- Two regexp_replace passes: squash junk runs to '-', then trim edge hyphens.

SELECT
  article_id,
  regexp_replace(
    regexp_replace(lower(title), '[^a-z0-9]+', '-', 'g'),
    '^-+|-+$', '', 'g'
  ) AS slug
FROM articles
ORDER BY article_id;
