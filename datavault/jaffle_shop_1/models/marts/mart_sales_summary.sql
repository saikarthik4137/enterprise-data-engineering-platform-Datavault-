WITH customer_summary AS (

    SELECT *
    FROM BV_CUSTOMER_SPEND

)

SELECT

    ID,
    NAME,

    total_transactions,

    total_spend,

    avg_spend,

    first_purchase_date,

    latest_purchase_date,

    CASE
        WHEN total_spend >= 1000 THEN 'HIGH VALUE'
        WHEN total_spend >= 500 THEN 'MEDIUM VALUE'
        ELSE 'LOW VALUE'
    END AS customer_segment

FROM customer_summary