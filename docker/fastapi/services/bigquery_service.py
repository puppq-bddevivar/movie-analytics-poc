# fastapi/services/bigquery_service.py
from google.cloud import bigquery
import os

PROJECT = os.getenv("PROJECT_ID")
DATASET = os.getenv("DATASET_ID", "movie_analytics")
client = bigquery.Client(project=PROJECT)

def get_top_movies(limit: int = 10):
    sql = f"""
    SELECT title, release_year, rating, num_votes
    FROM `{PROJECT}.{DATASET}.movies_cleaned`
    ORDER BY rating DESC, num_votes DESC
    LIMIT {limit}
    """
    return [dict(row) for row in client.query(sql)]

def get_top_genres(limit: int = 10):
    sql = f"""
    SELECT genre, movie_count, avg_rating, total_votes
    FROM `{PROJECT}.{DATASET}.genre_revenue`
    ORDER BY movie_count DESC
    LIMIT {limit}
    """
    return [dict(row) for row in client.query(sql)]
