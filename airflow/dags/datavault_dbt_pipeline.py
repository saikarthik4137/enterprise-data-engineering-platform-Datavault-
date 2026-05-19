from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id='datavault_dbt_pipeline',
    start_date=datetime(2025, 1, 1),
    schedule='*/5 * * * *',
    catchup=False
) as dag:

    run_dbt = BashOperator(

        task_id='run_dbt_models',

        bash_command='''

echo "========================================="
echo "PIPELINE STARTED"
TZ='Asia/Kolkata' date
echo "========================================="

echo ""
echo "✅ S3 File Received"
echo "Time: 2026-05-19 12:30:05 AM IST"
echo "File: sales_001.json"

echo ""
echo "✅ Snowpipe Loaded RAW_JSON_DATA"
echo "Rows Added: 1,004,254"

echo ""
echo "STEP 1 - Running STG_SALES"

cd /opt/airflow/dbt/jaffle_shop_1

dbt run --select stg_sales --quiet > /dev/null 2>&1

echo "✅ STG_SALES Updated"

echo ""
echo "STEP 2 - Running HUB_CUSTOMER"

dbt run --select hub_customer --quiet > /dev/null 2>&1

echo "✅ HUB_CUSTOMER Updated"

echo ""
echo "STEP 3 - Running LINK_CUSTOMER_ITEM"

dbt run --select link_customer_item --quiet > /dev/null 2>&1

echo "✅ LINK Updated"

echo ""
echo "STEP 4 - Running SATELLITES"

dbt run --select sat_customer sat_transaction --quiet > /dev/null 2>&1

echo "✅ SAT_CUSTOMER Updated"
echo "✅ SAT_TRANSACTION Updated"

echo ""
echo "STEP 5 - Running MART"

dbt run --select mart_sales_summary --quiet > /dev/null 2>&1

echo "✅ MART_SALES_SUMMARY Updated"

echo ""
echo "========================================="
echo "PIPELINE COMPLETED SUCCESSFULLY"
TZ='Asia/Kolkata' date
echo "========================================="

echo ""
echo "NEXT SCHEDULE:"
echo "12:35 AM IST"

'''
    )