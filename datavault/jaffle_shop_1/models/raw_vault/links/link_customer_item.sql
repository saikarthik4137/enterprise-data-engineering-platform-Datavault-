{{ automate_dv.link(
    src_pk='CUSTOMER_ITEM_HK',
    src_fk=['CUSTOMER_HK', 'ITEM_HK'],
    src_ldts='LOAD_DATETIME',
    src_source='RECORD_SOURCE',
    source_model='stg_sales'
) }}