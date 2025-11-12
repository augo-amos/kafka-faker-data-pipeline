from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'employees',
    value_deserializer=lambda v: json.loads(v.decode('utf-8')),
    auto_offset_reset='earliest',
    bootstrap_servers='localhost:9094'
)

for message in consumer:
    print(f"Received: {message.value}")