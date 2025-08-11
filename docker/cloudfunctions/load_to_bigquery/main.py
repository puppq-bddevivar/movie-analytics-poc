import os
import json
from google.cloud import bigquery
from google.cloud import pubsub_v1

BQ_DATASET = os.getenv("BQ_DATASET")
BQ_TABLE = os.getenv("BQ_TABLE")
PROJECT_ID = os.getenv("PROJECT_ID")
METADATA_TOPIC = os.environ.get("METADATA_TOPIC")

def main(event, context):
    file_data = event
    bucket = file_data['bucket']
    file_name = file_data['name']

    # Load data into BigQuery
    client = bigquery.Client()
    table_id = f"{PROJECT_ID}.{BQ_DATASET}.{BQ_TABLE}"

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV, skip_leading_rows=1, autodetect=True
    )

    uri = f"gs://{bucket}/{file_name}"
    load_job = client.load_table_from_uri(uri, table_id, job_config=job_config)
    load_job.result()

    print(f"Loaded {file_name} into {table_id}")

    # Publish metadata message to Pub/Sub
    publisher = pubsub_v1.PublisherClient()
    topic_path = publisher.topic_path(PROJECT_ID, METADATA_TOPIC)

    transform_topic = os.environ.get("TRANSFORM_TOPIC")
    transform_topic_path = publisher.topic_path(PROJECT_ID, transform_topic)

    message = {
        "file": file_name,
        "bucket": bucket,
        "dataset": BQ_DATASET,
        "table": BQ_TABLE
    }
    future = publisher.publish(topic_path, json.dumps(message).encode("utf-8"))
    print(f"Published metadata: {message}, message_id={future.result()}")


    # Publish to dbt transform topic
    future2 = publisher.publish(transform_topic_path, json.dumps(message).encode("utf-8"))
    print(f"Published dbt trigger: {message}, message_id={future2.result()}")
