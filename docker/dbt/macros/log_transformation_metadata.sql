{% macro log_transformation_metadata(model_name) %}
INSERT INTO `{{ target.project }}.{{ target.dataset }}.metadata_transformations`
    (model_name, run_id, execution_time)
VALUES (
           '{{ model_name }}',
           '{{ run_id }}',
           CURRENT_TIMESTAMP()
       )
{% endmacro %}
