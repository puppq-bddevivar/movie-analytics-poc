# fastapi/services/metadata_service.py
from google.cloud import bigquery
import os

PROJECT = os.getenv("PROJECT_ID")
DATASET = os.getenv("DATASET_ID", "movie_analytics")
client = bigquery.Client(project=PROJECT)

def get_file_metadata(limit: int = 20):
    sql = f"""
    SELECT file_name, upload_time, row_count
    FROM `{PROJECT}.{DATASET}.metadata_files`
    ORDER BY upload_time DESC
    LIMIT {limit}
    """
    return [dict(row) for row in client.query(sql)]

def get_load_metadata(limit: int = 20):
    sql = f"""
    SELECT load_id, file_name, row_count, status, load_time
    FROM `{PROJECT}.{DATASET}.metadata_loads`
    ORDER BY load_time DESC
    LIMIT {limit}
    """
    return [dict(row) for row in client.query(sql)]

def get_table_stats():
    sql = f"""
    SELECT table_schema, table_name, row_count, ROUND(size_bytes/1024/1024,2) AS size_mb
    FROM `{PROJECT}.{DATASET}.INFORMATION_SCHEMA.TABLES`
    ORDER BY size_mb DESC
    """
    return [dict(row) for row in client.query(sql)]
