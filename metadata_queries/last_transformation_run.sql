SELECT model_name, run_id, execution_time
FROM `{{ project_id }}.movie_analytics.metadata_transformations`
ORDER BY execution_time DESC
    LIMIT 1;

