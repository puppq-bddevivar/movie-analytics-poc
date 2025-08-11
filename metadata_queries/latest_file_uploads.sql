SELECT file_name, upload_time, row_count
FROM `{{ project_id }}.movie_analytics.metadata_files`
ORDER BY upload_time DESC
    LIMIT 10;

