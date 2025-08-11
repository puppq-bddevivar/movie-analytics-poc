from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security.api_key import APIKeyHeader
from services import bigquery_service, metadata_service
import os

API_KEY = os.getenv("API_KEY", "supersecretapikey")
api_key_header = APIKeyHeader(name="x-api-key")

def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API Key")

app = FastAPI(title="Movie Analytics API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # adjust for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/analytics/top-movies", dependencies=[Depends(verify_api_key)])
def top_movies():
    return bigquery_service.get_top_movies()

@app.get("/analytics/top-genres", dependencies=[Depends(verify_api_key)])
def top_genres():
    return bigquery_service.get_top_genres()

@app.get("/metadata/files", dependencies=[Depends(verify_api_key)])
def files_metadata():
    return metadata_service.get_file_metadata()

@app.get("/metadata/loads", dependencies=[Depends(verify_api_key)])
def loads_metadata():
    return metadata_service.get_load_metadata()

@app.get("/metadata/tables", dependencies=[Depends(verify_api_key)])
def tables_metadata():
    return metadata_service.get_table_stats()

