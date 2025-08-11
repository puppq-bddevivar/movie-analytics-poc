import os
import json
import subprocess
from google.cloud import pubsub_v1

PROJECT = os.environ.get("PROJECT_ID")
TOPIC = os.environ.get("TRANSFORM_TOPIC")
SUB_NAME = "sub_transform_runner"
KEYFILE = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS", "../../key.json")

# Set credentials for Google APIs (BigQuery, Pub/Sub)
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = KEYFILE

subscriber = pubsub_v1.SubscriberClient()
topic_path = f"projects/{PROJECT}/topics/{TOPIC}"
sub_path = f"projects/{PROJECT}/subscriptions/{SUB_NAME}"

# Create topic/subscription if not exist
publisher = pubsub_v1.PublisherClient()
try:
    publisher.create_topic(name=topic_path)
except Exception:
    pass
try:
    subscriber.create_subscription(name=sub_path, topic=topic_path)
except Exception:
    pass

def callback(message):
    print("Received transform message:", message.data)
    try:
        payload = json.loads(message.data.decode("utf-8"))
    except Exception:
        payload = {"raw": message.data.decode("utf-8")}
    print("Running dbt...")
    # Run dbt in /app (should contain dbt_project.yml and models)
    ret = subprocess.run(["dbt", "run"], cwd="/app")
    print("dbt run finished with code", ret.returncode)
    message.ack()

future = subscriber.subscribe(sub_path, callback=callback)
print(f"Listening for messages on {sub_path} ...")
try:
    future.result()
except KeyboardInterrupt:
    future.cancel()