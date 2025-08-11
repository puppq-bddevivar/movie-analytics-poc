SELECT
    imdb_id,
    title,
    CAST(startYear AS INTEGER) AS release_year,
    CAST(rating AS DOUBLE) AS rating,
    CAST(numVotes AS INTEGER) AS num_votes,
    regexp_replace(genres, '\\[|\\]|\'', '') AS genres_raw,
  type,
  orign_country,
  language
FROM staging_movies
WHERE rating IS NOT NULL
  AND startYear >= 2010;

