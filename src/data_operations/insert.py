import psycopg2
from pg.db import connect
from data_operations.table import check_table_exists
from data_operations.table import create_table
from api_requests.weather.mock import mock_fetch_current_data


def insert_current_data(data):
    print('Inserting current weather data...')
    try:
        if check_table_exists() is False:
            create_table()
        
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO dev.raw_weather_data(
            lat,
            lon,
            city,
            region,
            country,
            time_zone,
            temp_c,
            wind_mph,
            wind_dir,
            pressure_in,
            humidity,
            created_at,
            updated_at
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW());
        """, (
            data['location']['lat'],
            data['location']['lon'],
            data['location']['name'],
            data['location']['region'],
            data['location']['country'],
            data['location']['tz_id'],
            data['current']['temp_c'],
            data['current']['wind_mph'],
            data['current']['wind_dir'],
            data['current']['pressure_in'],
            data['current']['humidity']
        ))
        conn.commit()
        print('Current weather data is inserted')
    except psycopg2.Error as e:
        print(f"Failed to insert data due to {e}")
