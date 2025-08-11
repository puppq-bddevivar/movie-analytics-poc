{{ config(materialized='table') }}

WITH raw AS (
    SELECT
        CAST(imdb_id AS STRING) AS imdb_id,
        title,
        SAFE_CAST(startYear AS INT64) AS release_year,
        SAFE_CAST(rating AS FLOAT64) AS rating,
        SAFE_CAST(numVotes AS INT64) AS num_votes,
        genres
    FROM {{ source('staging', 'movies') }}
)

SELECT
    imdb_id,
    title,
    release_year,
    rating,
    num_votes,
    REGEXP_REPLACE(genres, r"[\[\]']","") AS genres_raw
FROM raw
WHERE rating IS NOT NULL
  AND release_year >= 2010

