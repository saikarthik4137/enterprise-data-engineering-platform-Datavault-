WITH source_data AS (

    SELECT *
    FROM SALES_DB.PUBLIC.cleaned_flattened_data

)

SELECT

    MD5(id::STRING)::STRING AS customer_hk,

    MD5(item_id::STRING)::STRING AS item_hk,

    MD5(
        CONCAT(
            id::STRING,
            item_id::STRING
        )
    )::STRING AS customer_item_hk,

    id,
    name,
    amount,
    created_at,
    is_active,
    item_id,
    price,

    CURRENT_TIMESTAMP() AS load_datetime,

    'S3_JSON_PIPELINE' AS record_source,

    MD5(
        CONCAT(
            COALESCE(name, ''),
            COALESCE(amount::STRING, '')
        )
    )::STRING AS hashdiff

FROM source_data