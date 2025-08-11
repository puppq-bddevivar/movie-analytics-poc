SELECT table_schema, table_name, row_count, ROUND(size_bytes/1024/1024,2) AS size_mb
FROM `{{ project_id }}.movie_analytics.INFORMATION_SCHEMA.TABLES`
ORDER BY size_mb DESC;
