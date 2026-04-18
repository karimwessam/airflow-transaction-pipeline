# ⚡ Airflow Transaction Processing Pipeline

An Apache Airflow DAG that simulates a transaction processing pipeline, running every 10 minutes. The pipeline logs the current time, aggregates transactions, processes them via an external Python script, and automatically sends an email report.

---

## 📋 Project Overview

This project demonstrates a complete Airflow pipeline with four sequential tasks:

| Task | Operator | Description |
|------|----------|-------------|
| `task1` | `PythonOperator` | Logs the pipeline start timestamp |
| `task2` | `PythonOperator` | Aggregates transactions and writes a report to disk |
| `task3` | `BashOperator` | Runs an external Python script to append a processing timestamp |
| `task4` | `EmailOperator` | Sends the final report via email |

---

## 🗂️ Project Structure

```
airflow-transaction-pipeline/
│
├── dags/
│   └── transaction_dag.py         # Main Airflow DAG definition
│
├── scripts/
│   └── process_transactions.py    # External script run by BashOperator
│
├── samples/
│   └── transactions_report.txt    # Sample generated report output
│
└── README.md
```

---

## 🔄 DAG Flow

```
task1 (PythonOperator)
  → task2 (PythonOperator)
    → task3 (BashOperator)
      → task4 (EmailOperator)
```

### DAG Graph (Airflow UI)

![DAG Graph](dag_graph.png)

---

## 📧 Email Report Output

The pipeline sends an automated email containing the daily transaction summary:

![Email Report](email_report.jpg)

---

## 📄 Sample Report (`transactions_report.txt`)

```
Daily Transaction Report
Number of transactions: 4
Total amount: 1070
Processed at 2026-04-18 09:34:11.010651
```

---

## ⚙️ Setup & Requirements

### Prerequisites
- Python 3.8+
- Apache Airflow 2.x
- SMTP configured in Airflow for email sending

### Installation

```bash
# Clone the repository
git clone https://github.com/karimwessam/airflow-transaction-pipeline.git
cd airflow-transaction-pipeline

# Install Airflow (if not already installed)
pip install apache-airflow

# Copy DAG to your Airflow DAGs folder
cp dags/transaction_dag.py ~/airflow/dags/

# Copy script to /data directory
sudo mkdir -p /data
cp scripts/process_transactions.py /data/
```

### Running the Pipeline

1. Start the Airflow webserver and scheduler:
```bash
airflow webserver --port 8080
airflow scheduler
```

2. Open the Airflow UI at `http://localhost:8080`
3. Enable the `Transactions` DAG
4. The pipeline will trigger automatically every 10 minutes

---

## 📬 Email Configuration

Make sure your Airflow `airflow.cfg` has SMTP settings configured:

```ini
[smtp]
smtp_host = your_smtp_host
smtp_starttls = True
smtp_ssl = False
smtp_user = your_email@example.com
smtp_password = your_password
smtp_port = 587
smtp_mail_from = your_email@example.com
```

---

## 👤 Author

**Karim Wessam**  
[GitHub](https://github.com/karimwessam)
