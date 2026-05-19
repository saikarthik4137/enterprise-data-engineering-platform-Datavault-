WITH source_data AS (

    SELECT
        CUSTOMER_HK,
        NAME,
        AMOUNT,
        IS_ACTIVE,
        HASHDIFF,
        LOAD_DATETIME,
        RECORD_SOURCE

    FROM STG_SALES

)

SELECT DISTINCT
    CUSTOMER_HK,
    NAME,
    AMOUNT,
    IS_ACTIVE,
    HASHDIFF,
    LOAD_DATETIME,
    RECORD_SOURCE

FROM source_data