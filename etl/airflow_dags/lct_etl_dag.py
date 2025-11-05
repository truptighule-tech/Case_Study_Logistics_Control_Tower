from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import pandas as pd
import os

default_args = {
    'owner': 'lct',
    'depends_on_past': False,
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

with DAG('lct_batch_etl', start_date=datetime(2025,1,1), schedule_interval='@daily', default_args=default_args, catchup=False) as dag:

    def transform_suppliers():
        data_dir = os.path.join('/opt', 'data')
        # in local dev you can mount data_outputs to /opt/data
        suppliers = pd.read_csv(os.path.join(data_dir, 'suppliers.csv'))
        os.makedirs('/opt/warehouse/staging', exist_ok=True)
        suppliers.to_parquet('/opt/warehouse/staging/suppliers.parquet', index=False)

    def transform_pos():
        data_dir = os.path.join('/opt', 'data')
        po = pd.read_csv(os.path.join(data_dir, 'purchase_orders.csv'), parse_dates=['order_date','promised_date'])
        po['days_to_promised'] = (po['promised_date'] - po['order_date']).dt.days
        os.makedirs('/opt/warehouse/curated', exist_ok=True)
        po.to_parquet('/opt/warehouse/curated/purchase_orders.parquet', index=False)

    t1 = PythonOperator(task_id='transform_suppliers', python_callable=transform_suppliers)
    t2 = PythonOperator(task_id='transform_pos', python_callable=transform_pos)

    t1 >> t2
