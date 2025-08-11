WITH exploded AS (
    SELECT
        imdb_id,
        title,
        release_year,
        rating,
        num_votes,
        trim(g) as genre
    FROM {{ ref('movies_cleaned') }},
         UNNEST(STRING_SPLIT(genres_raw, ',')) AS g
)
SELECT
    genre,
    COUNT(1) AS movie_count,
    ROUND(AVG(rating), 2) AS avg_rating,
    SUM(num_votes) AS total_votes
FROM exploded
GROUP BY genre
ORDER BY movie_count DESC;
