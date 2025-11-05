# Optional Kafka producer to replay generated CSVs into Kafka topics.
# Requires a running Kafka broker at localhost:9092.
# pip install kafka-python pandas
import pandas as pd
import json
import time
from kafka import KafkaProducer
import os

data_dir = os.path.join(os.path.dirname(__file__), "..", "data_outputs")
producer = KafkaProducer(bootstrap_servers='localhost:9092', value_serializer=lambda v: json.dumps(v).encode('utf-8'))

def send_csv(topic, path, delay=0.0):
    df = pd.read_csv(path)
    for _, r in df.iterrows():
        producer.send(topic, r.to_dict())
        if delay:
            time.sleep(delay)
    producer.flush()

if __name__ == "__main__":
    send_csv("shipments", os.path.join(data_dir, "shipments.csv"))
    send_csv("gps", os.path.join(data_dir, "gps_events.csv"), delay=0.01)
    print('Sent shipments and gps to Kafka (if broker running).')
