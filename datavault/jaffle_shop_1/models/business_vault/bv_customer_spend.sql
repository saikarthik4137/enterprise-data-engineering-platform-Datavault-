WITH customer_data AS (

    SELECT
        hc.ID,
        sc.NAME,
        st.AMOUNT,
        st.CREATED_AT

    FROM HUB_CUSTOMER hc

    INNER JOIN SAT_CUSTOMER sc
        ON hc.CUSTOMER_HK = sc.CUSTOMER_HK

    INNER JOIN LINK_CUSTOMER_ITEM lci
        ON hc.CUSTOMER_HK = lci.CUSTOMER_HK

    INNER JOIN SAT_TRANSACTION st
        ON lci.CUSTOMER_ITEM_HK = st.CUSTOMER_ITEM_HK

)

SELECT
    ID,
    NAME,

    COUNT(*) AS total_transactions,

    SUM(AMOUNT) AS total_spend,

    AVG(AMOUNT) AS avg_spend,

    MIN(CREATED_AT) AS first_purchase_date,

    MAX(CREATED_AT) AS latest_purchase_date

FROM customer_data

GROUP BY ID, NAME