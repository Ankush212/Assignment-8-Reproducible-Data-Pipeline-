# Assignment 8 – Reproducible Data Pipeline

## Project Overview

This project implements a reproducible, containerized data pipeline using Python, PostgreSQL, and Redis.

The application connects to PostgreSQL and Redis, processes sample records, and stores the processing count in Redis.

The complete environment is managed using Docker and Docker Compose to ensure consistent execution across different systems.

## Technologies Used

- Python 3.12.8
- Poetry 1.8.5
- PostgreSQL 16.6
- Redis 7.4.2
- Docker
- Docker Compose
- pytest (if configured in the project)

## Project Structure

```text
Assignment8_Reproducibility/
│
├── app/
│   └── main.py
│
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── poetry.lock
├── .env
├── .dockerignore
└── README.md
```

## Environment Configuration

The project uses the following pinned versions:

| Component | Version |
|---|---|
| Python | 3.12.8-slim |
| Poetry | 1.8.5 |
| PostgreSQL | 16.6 |
| Redis | 7.4.2 |
| psycopg2-binary | 2.9.10 |
| redis (Python client) | 5.2.1 |

Docker base images are pinned using SHA256 digests to ensure consistent image selection.

## Dependency Management

Poetry manages Python dependencies.

The following files are used:

- `pyproject.toml`: Defines project metadata and dependency versions.
- `poetry.lock`: Locks the resolved dependency versions.

Validate the configuration:

```bash
poetry check --lock
```

View installed dependencies:

```bash
poetry show --tree
```

## Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/Ankush212/Assignment-8-Reproducible-Data-Pipeline-.git
cd Assignment8_Reproducibility
```

### 2. Configure environment variables

Create a `.env` file using the required variables:

```env
POSTGRES_DB=pipeline_db
POSTGRES_USER=pipeline_user
POSTGRES_PASSWORD=your_password
POSTGRES_HOST=db
POSTGRES_PORT=5432
REDIS_HOST=redis
REDIS_PORT=6379
```

Use your own secure database password.

### 3. Build the Docker application

```bash
docker compose build --no-cache app
```

### 4. Start all services

```bash
docker compose up -d
```

### 5. Check running containers

```bash
docker compose ps
```

### 6. View application logs

```bash
docker logs assignment8_python_app
```

## Q4 – Environment Reproducibility

The entire environment is configured to ensure reproducible execution.

The following measures were implemented:

1. Pinned the Python base image to version 3.12.8-slim.
2. Pinned Poetry to version 1.8.5.
3. Pinned PostgreSQL to version 16.6.
4. Pinned Redis to version 7.4.2.
5. Used SHA256 image digests for Docker images.
6. Pinned Python package dependencies.
7. Maintained `poetry.lock` for dependency consistency.
8. Validated the Poetry configuration using `poetry check --lock`.
9. Rebuilt the Docker application using `--no-cache`.
10. Verified all containers and database connections.

## Verification Results

| Verification | Result |
|---|---|
| Python version | 3.12.8 |
| PostgreSQL version | 16.6 |
| Redis version | 7.4.2 |
| PostgreSQL connection | Successful |
| Redis connection | Successful |
| Records processed | 3 |
| Redis processed_records | 3 |
| Docker build | Successful |
| Docker containers | Running |

### Sample Application Output

```text
PostgreSQL connected successfully!
Redis connected successfully!
Successfully processed 3 records!
Redis processed_records: 3
Pipeline completed. Keeping container alive for verification...
```

## Stopping the Containers

To stop all project containers:

```bash
docker compose down
```

To stop containers and remove the associated PostgreSQL volume:

```bash
docker compose down -v
```

**Warning:** The second command deletes the PostgreSQL volume and its stored data.

## Conclusion

This project demonstrates how Docker, Docker Compose, Poetry, and lock files can be used to create a consistent and reproducible multi-container Python data pipeline.

The application was successfully built, executed, and verified using pinned software versions and Docker image digests.
