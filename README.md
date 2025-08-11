Movie Analytics POC
A Proof of Concept for data ingestion, transformation, and metadata tracking on Google Cloud Platform (GCP) using:

BigQuery — Data warehouse

Cloud Functions — Data ingestion & metadata capture

Pub/Sub — Event-driven orchestration

dbt — Data transformation

FastAPI — REST API backend (Cloud Run)

Docker Compose — Local development environment

GitHub Actions — CI/CD pipeline

📂 Folder Structure
bash
Copy
Edit
movie-analytics-poc/
├── backend/                  # FastAPI backend
├── cloud_functions/          # GCP ingestion & metadata capture functions
├── dbt_project/              # dbt transformation project
├── metadata_queries/         # Prebuilt SQL queries for metadata reporting
├── data/                     # Sample CSV for local testing
├── .github/workflows/        # GitHub Actions CI/CD pipeline
├── docker-compose.yml        # Local multi-service stack
└── README.md
🚀 Features
Phase 1 — GCP Project setup

Phase 2 — Data ingestion to BigQuery staging

Phase 3 — dbt transformations with metadata logging

Phase 4 — Metadata queries for audit & lineage

Phase 5 — FastAPI backend with CORS + API key authentication

🔹 Local Development Setup
1. Clone Repo
   bash
   Copy
   Edit
   git clone https://github.com/your-username/movie-analytics-poc.git
   cd movie-analytics-poc
2. Environment Variables
   Create .env in project root:

bash
Copy
Edit
GOOGLE_APPLICATION_CREDENTIALS=/secrets/your-service-account.json
PROJECT_ID=your-gcp-project-id
BQ_DATASET=movie_analytics
API_KEY=supersecretapikey
3. Run Locally with Docker Compose
   bash
   Copy
   Edit
   docker-compose up -d
   This will start:

dbt container

FastAPI backend

Local BigQuery emulator (optional)

Pub/Sub emulator (optional)

4. Simulate File Upload
   bash
   Copy
   Edit
   gsutil cp data/movies.csv gs://your-local-bucket/movies.csv
   Cloud Function load_to_bigquery will:

Load CSV into BigQuery staging table.

Publish event to Pub/Sub.

Trigger capture_metadata to log metadata.

🔹 Deploy to GCP
1. Deploy Cloud Functions
   bash
   Copy
   Edit
   gcloud functions deploy load_to_bigquery \
   --runtime python310 \
   --trigger-resource your-bucket \
   --trigger-event google.storage.object.finalize \
   --region us-central1

gcloud functions deploy capture_metadata \
--runtime python310 \
--trigger-topic metadata-topic \
--region us-central1
2. Deploy FastAPI Backend to Cloud Run
   bash
   Copy
   Edit
   cd backend
   gcloud builds submit --tag gcr.io/$PROJECT_ID/movie-analytics-backend
   gcloud run deploy movie-analytics-backend \
   --image gcr.io/$PROJECT_ID/movie-analytics-backend \
   --platform managed \
   --allow-unauthenticated
   🔹 API Endpoints
   Endpoint	Description	Method
   /analytics/top-movies	Returns top movies	GET
   /analytics/top-genres	Returns top genres	GET
   /metadata/files	List uploaded files metadata	GET
   /metadata/loads	List ingestion metadata	GET
   /metadata/tables	BigQuery table stats	GET

Example:

bash
Copy
Edit
curl -H "x-api-key: supersecretapikey" \
https://<cloud-run-url>/analytics/top-movies
🔹 Metadata Queries
Stored in metadata_queries/:

latest_file_uploads.sql

table_size_rowcount.sql

last_transformation_run.sql

Run locally:

bash
Copy
Edit
bq query --use_legacy_sql=false < metadata_queries/latest_file_uploads.sql
🔹 CI/CD with GitHub Actions
Workflow: .github/workflows/ci.yml

Runs unit tests for backend & cloud functions

Builds & pushes Docker images

Deploys to Cloud Run on main branch merge

📜 License
MIT — Free to use & modify.