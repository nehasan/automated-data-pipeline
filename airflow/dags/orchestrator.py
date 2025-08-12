import os
import sys
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta
from data_operations.main import fetch_n_load

default_args = {
    'owner': 'nhasan',
    'description': 'A DAG to orchestrate weather data',
    # 'start_date': datetime(2025, 8, 8),
    'start_date': str(datetime.now().date()),
    'catchup': False
}

dag = DAG(
    dag_id='weather-api-orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=1)
)

with dag:
    task1 = PythonOperator(
        task_id='example_task',
        python_callable=fetch_n_load
    )
