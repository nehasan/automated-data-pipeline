import psycopg2
from pg.db import connect

def check_table_exists() -> bool:
    try:
        print('Checking table existance...')
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
        SELECT EXISTS (
            SELECT FROM information_schema.tables
            WHERE table_schema = 'dev'
            AND table_name = 'raw_weather_data'
        )
        """)
        print(f"Check table existance result: {cursor.fetchone()[0]}")
        table_exists = cursor.fetchone()
        return bool(table_exists and table_exists[0])
    except psycopg2.Error as e:
        print(f"Checking table existance failed due to {e}")
        return False


def create_table():
    try:
        print('Creating table if not exists...')
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
        CREATE SCHEMA IF NOT EXISTS dev;
        CREATE TABLE IF NOT EXISTS dev.raw_weather_data(
            id SERIAL PRIMARY KEY,
            lat FLOAT,
            lon FLOAT,
            city TEXT,
            region TEXT,
            country TEXT,
            time_zone TEXT,
            temp_c FLOAT,
            wind_mph FLOAT,
            wind_dir TEXT,
            pressure_in FLOAT,
            humidity FLOAT,
            created_at TIMESTAMP DEFAULT NOW(),
            updated_at TIMESTAMP
        );
        """)
        conn.commit()
        print('Table raw_weather_data created')
    except psycopg2.Error as e:
        print(f"Failed to create raw_weather_data table due to {e}")

