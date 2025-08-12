import subprocess
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta


def run_dbt_process():
    dbt_command = [
        'docker',
        'exec',
        'dbt',
        'dbt',
        'run'
    ]
    subprocess.run(dbt_command, check=True)


default_args = {
    'owner': 'nhasan',
    'description': 'A DAG to orchestrate dbt command',
    'start_date': str(datetime.now().date()),
    'catchup': False
}

dag = DAG(
    'dbt-command-orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=1),
)

with dag:
    task2 = PythonOperator(
        task_id='dbt-command-task',
        python_callable=run_dbt_process
    )
