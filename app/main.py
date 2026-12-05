import os
import time
import psycopg2
import redis


def connect_postgres():
    """Connect Python to PostgreSQL."""

    for attempt in range(10):
        try:
            connection = psycopg2.connect(
                host=os.getenv("POSTGRES_HOST", "db"),
                database=os.getenv("POSTGRES_DB", "pipeline_db"),
                user=os.getenv("POSTGRES_USER", "pipeline_user"),
                password=os.getenv("POSTGRES_PASSWORD"),
                port=int(os.getenv("POSTGRES_PORT", "5432")),
            )

            print("PostgreSQL connected successfully!")
            return connection

        except psycopg2.OperationalError:
            print(f"Waiting for PostgreSQL... Attempt {attempt + 1}/10")
            time.sleep(3)

    raise RuntimeError("PostgreSQL connection failed!")


def connect_redis():
    """Connect Python to Redis."""

    client = redis.Redis(
        host=os.getenv("REDIS_HOST", "redis"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        decode_responses=True,
    )

    for attempt in range(10):
        try:
            client.ping()
            print("Redis connected successfully!")
            return client

        except redis.RedisError:
            print(f"Waiting for Redis... Attempt {attempt + 1}/10")
            time.sleep(3)

    raise RuntimeError("Redis connection failed!")


def process_data():

    records = [
        ("Ankush", "Python", 90),
        ("Rahul", "Docker", 85),
        ("Priya", "PostgreSQL", 95),
    ]

    connection = connect_postgres()
    redis_client = connect_redis()

    try:
        with connection:
            with connection.cursor() as cursor:

                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS student_records (
                        id SERIAL PRIMARY KEY,
                        name VARCHAR(100) NOT NULL,
                        subject VARCHAR(100) NOT NULL,
                        marks INTEGER NOT NULL
                    )
                """)

                for record in records:
                    cursor.execute(
                        """
                        INSERT INTO student_records
                        (name, subject, marks)
                        VALUES (%s, %s, %s)
                        """,
                        record,
                    )

        total_records = len(records)

        redis_client.set("processed_records", total_records)

        print(f"Successfully processed {total_records} records!")

        print(
            "Redis processed_records:",
            redis_client.get("processed_records")
        )

    finally:
        connection.close()
        redis_client.close()


if __name__ == "__main__":
    process_data()
