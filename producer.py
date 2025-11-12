from kafka import KafkaProducer
from faker import Faker
import time
import json

fake = Faker()
producer = KafkaProducer(
    bootstrap_servers='localhost:9094',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

topic = 'employees'

def generate_employee_data():
    return {
        'name': fake.name(),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'address': fake.address()
    }

while True:
    employee_data = generate_employee_data()
    producer.send(topic, employee_data)
    print(f"Sent: {employee_data}")
    time.sleep(5)