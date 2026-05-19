from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from datetime import datetime

with DAG(
    dag_id='sales_json_pipeline',
    start_date=datetime(2025, 1, 1),
    schedule='*/5 * * * *',
    catchup=False,
    tags=['snowflake', 'json', 'sales']
) as dag:

    transform_clean_data = SQLExecuteQueryOperator(
        task_id='transform_clean_data',
        conn_id='snowflake_conn',
        sql="""

CREATE OR REPLACE TABLE SALES_DB.PUBLIC.cleaned_flattened_data AS

WITH clean_data AS (

    SELECT
        SRC:id::INT AS id,
        TRIM(SRC:name::STRING) AS name,
        TRY_CAST(SRC:amount::STRING AS FLOAT) AS amount,
        TRY_TO_DATE(SRC:created_at::STRING) AS created_at,
        SRC:is_active::BOOLEAN AS is_active,
        f.VALUE:item_id::INT AS item_id,
        TRY_TO_NUMBER(f.VALUE:price::STRING) AS price,
        TRY_TO_NUMBER(f.VALUE:price::STRING)
            * TRY_CAST(SRC:amount::STRING AS FLOAT) AS total_value,
        CURRENT_TIMESTAMP() AS loaded_at

    FROM SALES_DB.PUBLIC.raw_json_data,
    LATERAL FLATTEN(INPUT => SRC:nested:items) f

    WHERE SRC:id IS NOT NULL
      AND SRC:name IS NOT NULL
      AND TRY_CAST(SRC:amount::STRING AS FLOAT) IS NOT NULL
      AND TRY_CAST(SRC:amount::STRING AS FLOAT) >= 0
      AND TRY_TO_DATE(SRC:created_at::STRING) IS NOT NULL
      AND TRY_TO_NUMBER(f.VALUE:price::STRING) IS NOT NULL
      AND TRY_TO_NUMBER(f.VALUE:price::STRING) >= 0
),

dedup AS (

    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY id, item_id
            ORDER BY created_at DESC
        ) AS rn

    FROM clean_data
)

SELECT
    id,
    name,
    amount,
    created_at,
    is_active,
    item_id,
    price,
    total_value,
    loaded_at

FROM dedup
WHERE rn = 1;

"""
    )