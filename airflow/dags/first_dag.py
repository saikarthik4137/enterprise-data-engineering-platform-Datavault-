from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def start_pipeline():
    print("Snowflake ETL Pipeline Started Successfully")

with DAG(
    dag_id="snowflake_learning_pipeline",
    start_date=datetime(2025,1,1),
    schedule="@daily",
    catchup=False,
    tags=["snowflake", "learning"]
) as dag:

    task1 = PythonOperator(
        task_id="start_etl",
        python_callable=start_pipeline
    )