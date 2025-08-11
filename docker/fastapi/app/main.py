# docker/fastapi/app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import duckdb
import os

DUCKDB_FILE = os.environ.get("DUCKDB_FILE", "/data/movies.duckdb")

app = FastAPI(title="Movie Analytics (local Docker)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def _con():
    # create file if missing to avoid errors
    if not os.path.exists(DUCKDB_FILE):
        open(DUCKDB_FILE, "a").close()
    return duckdb.connect(DUCKDB_FILE)

@app.get("/analytics/top-movies")
def top_movies(limit: int = 10):
    con = _con()
    try:
        rows = con.execute(f"""
            SELECT title, release_year, rating, num_votes
            FROM movies_cleaned
            ORDER BY rating DESC, num_votes DESC
            LIMIT {int(limit)};
        """).fetchall()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        con.close()
    return [dict(row) for row in rows]

@app.get("/analytics/top-genres")
def top_genres(limit: int = 20):
    con = _con()
    try:
        rows = con.execute(f"SELECT genre, movie_count, avg_rating, total_votes FROM genre_revenue LIMIT {int(limit)}").fetchall()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        con.close()
    return [dict(row) for row in rows]

@app.get("/metadata/files")
def metadata_files():
    con = _con()
    try:
        rows = con.execute("SELECT * FROM metadata_files ORDER BY upload_time DESC LIMIT 20").fetchall()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        con.close()
    return [dict(row) for row in rows]
