import os
import json
import base64
from datetime import datetime
from google.cloud import bigquery

# Load environment variables
PROJECT_ID = os.environ.get("PROJECT_ID")
BQ_METADATA_DATASET = os.environ.get("BQ_METADATA_DATASET")
BQ_METADATA_TABLE = os.environ.get("BQ_METADATA_TABLE")

def main(event, context):
    """Triggered by a Pub/Sub message."""
    try:
        # Decode Pub/Sub message
        pubsub_message = base64.b64decode(event['data']).decode('utf-8')
        data = json.loads(pubsub_message) if pubsub_message else {}

        filename = data.get("file")
        file_size = data.get("size", None)
        timestamp = datetime.utcnow().isoformat()

        if not filename:
            print("No filename found in message.")
            return

        # Prepare BigQuery client
        client = bigquery.Client(project=PROJECT_ID)
        table_id = f"{PROJECT_ID}.{BQ_METADATA_DATASET}.{BQ_METADATA_TABLE}"

        # Prepare row for insertion
        row = {
            "filename": filename,
            "filesize": file_size,
            "processed_at": timestamp
        }

        # Insert row into BigQuery
        errors = client.insert_rows_json(table_id, [row])
        if errors:
            print(f"BigQuery insert errors: {errors}")
        else:
            print(f"Metadata inserted for file: {filename}")

    except Exception as e:
        print(f"Error processing message: {str(e)}")
