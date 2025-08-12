import psycopg2


def connect():
    try:
        print('Connecting to the postgres database...')
        conn = psycopg2.connect(
            host='db',
            port=5432,
            dbname='db',
            user='db_user',
            password='db_password'
        )
        print("Database connection successful")
        return conn
    except psycopg2.Error as e:
        print(f"Failed to connect postgres db due to {e}")
        raise
