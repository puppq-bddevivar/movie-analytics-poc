{{ config(materialized='table', post_hook="{{ log_transformation_metadata('genre_revenue') }}") }}

WITH exploded AS (
    SELECT
        imdb_id,
        title,
        release_year,
        rating,
        num_votes,
        TRIM(gen) AS genre
    FROM {{ ref('movies_cleaned') }},
         UNNEST(SPLIT(genres_raw, ',')) AS gen
)

SELECT
    genre,
    COUNT(1) AS movie_count,
    ROUND(AVG(rating), 2) AS avg_rating,
    SUM(num_votes) AS total_votes
FROM exploded
GROUP BY genre
ORDER BY movie_count DESC
