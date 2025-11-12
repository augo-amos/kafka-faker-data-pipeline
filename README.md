# Kafka Faker Data Pipeline

A real-time data streaming pipeline using Apache Kafka with Python clients that generates and consumes synthetic employee data.

## Overview

This project demonstrates a complete Kafka data pipeline with:
- **Producer**: Generates synthetic employee data using Faker library and streams it to Kafka
- **Consumer**: Reads the employee data from Kafka in real-time
- **Docker**: Containerized setup for easy deployment

## Features

- Real-time data generation with Faker library
- JSON serialization/deserialization for message handling
- Configurable Kafka producer and consumer
- Docker containerization
- Synthetic employee data including name, email, phone, and address

## Prerequisites

- Docker and Docker Compose
- Python 3.7+
- Apache Kafka (included in Docker setup)

## Project Structure

```
kafka-faker-pipeline/
├── producer.py
├── consumer.py
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 🏃‍♂️ Quick Start

### 1. Start Kafka with Docker

```bash
# Create a docker-compose.yml file with Kafka configuration
version: '3.8'
services:
  zookeeper:
    image: confluentinc/cp-zookeeper:latest
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181
      ZOOKEEPER_TICK_TIME: 2000

  kafka:
    image: confluentinc/cp-kafka:latest
    depends_on:
      - zookeeper
    ports:
      - "9094:9094"
    environment:
      KAFKA_BROKER_ID: 1
      KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9094
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
```

```bash
docker-compose up -d
```

### 2. Install Dependencies

```bash
pip install kafka-python faker
```

### 3. Run the Producer

```bash
python producer.py
```

### 4. Run the Consumer (in a new terminal)

```bash
python consumer.py
```

## Data Format

The producer generates employee data in the following JSON format:

```json
{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "phone": "+1-555-0123",
  "address": "123 Main St, City, State 12345"
}
```

## Configuration

- **Kafka Broker**: `localhost:9094`
- **Topic**: `employees`
- **Producer Delay**: 5 seconds between messages
- **Auto Offset Reset**: `earliest` (consumer starts from beginning)

## Docker Commands

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs kafka

# Check running containers
docker ps
```

## Monitoring

Check if Kafka is running properly:

```bash
# List Kafka topics
docker exec -it kafka-faker-pipeline-kafka-1 kafka-topics --list --bootstrap-server localhost:9094
```

## Development

### Adding New Data Fields

Modify the `generate_employee_data()` function in `producer.py` to include additional fields from Faker:

```python
def generate_employee_data():
    return {
        'name': fake.name(),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'address': fake.address(),
        'job': fake.job(),  # New field
        'company': fake.company()  # New field
    }
```

### Customizing Consumer Behavior

The consumer can be enhanced with:
- Data validation
- Database storage
- Real-time analytics
- Error handling and retry mechanisms

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

---