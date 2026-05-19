WITH source_data AS (

    SELECT
        ITEM_HK,
        ITEM_ID,
        PRICE,
        HASHDIFF,
        LOAD_DATETIME,
        RECORD_SOURCE

    FROM STG_SALES

)

SELECT DISTINCT
    ITEM_HK,
    ITEM_ID,
    PRICE,
    HASHDIFF,
    LOAD_DATETIME,
    RECORD_SOURCE

FROM source_data