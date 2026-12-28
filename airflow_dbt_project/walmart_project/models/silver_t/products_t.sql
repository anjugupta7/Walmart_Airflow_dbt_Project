{{
    config(
        materialized='incremental',
        unique_key='product_id',
        schema='silver_t'
    )
}}
select *
,current_timestamp() as processed_at
from {{ source('walmart', 'products') }}


{% if is_incremental() %}
    WHERE updated_timestamp > (select COALESCE(max(updated_timestamp), '1900-01-01') from {{ this }})
{% endif %}
