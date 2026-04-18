from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator  
from airflow.operators.email import EmailOperator  
from datetime import datetime, timedelta
from datetime import datetime

def current_time():
        now = datetime.now()
        print(f"Transaction pipeline started at {now}")
        
def transactions_list ():
        transactions = [120, 300, 450, 200]
        total = sum(transactions)
        count = len(transactions)
        with open('/data/transactions_report.txt', 'w') as s:
                s.write(f"""Daily Transaction Report
                        Number of transactions: {count}
                        Total amount: {total}"""
                        )
def read_file():
    with open('/data/transactions_report.txt', 'r') as r:
        return r.read()

with DAG (
        dag_id="Transactions",
        start_date=datetime(2026, 4, 3),
        schedule_interval=timedelta(minutes=10),
        catchup=False
    ) as dag:
        task1 = PythonOperator(
                task_id = "task1",
                python_callable =current_time     
        )
        task1

        task2 = PythonOperator(
                task_id=  "task2",
                python_callable = transactions_list
        )
        task2
        task3 = BashOperator(
                task_id = "task3",
                bash_command = 'python3 /data/process_transactions.py'      
        )
        task3
        
        task4 = EmailOperator(
             task_id = "task4",
             to = 'dipetir984@dwseal.com',
             subject = "Transaction Report",
             html_content = read_file()
)

        task1>>task2>>task3>>task4