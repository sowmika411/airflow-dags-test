from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime

# Define a Python function to be called by PythonOperator
def my_python_function():
    print("Hello from the Python function in airflow!")

with DAG(
    dag_id='my_first_airflow_dag',
    start_date=datetime(2023, 1, 1),
    schedule_interval='@daily',  # Runs daily
    catchup=False,  # Prevents backfilling for past missed runs
    tags=['example'],
) as dag:
    # Task 1: A BashOperator to execute a simple bash command
    start_task = BashOperator(
        task_id='start_greeting',
        bash_command='echo "Starting the DAG!"',
    )

    # Task 2: A PythonOperator to execute a Python function
    python_task = PythonOperator(
        task_id='execute_python_logic',
        python_callable=my_python_function,
    )

    # Task 3: Another BashOperator
    end_task = BashOperator(
        task_id='end_greeting',
        bash_command='echo "DAG execution complete!"',
    )

    # Define task dependencies
    start_task >> python_task >> end_task