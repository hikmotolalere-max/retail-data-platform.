{{
    config(
        materialized='incremental',
        unique_key='order_id'
    )
}}

SELECT
    order_id,
    customer_id,
    shipping_address_id,
    order_date,
    status,
    total_amount,
    created_at,
    updated_at
FROM {{ ref('stg_orders') }}

{% if is_incremental() %}
WHERE updated_at > (
    SELECT COALESCE(MAX(updated_at), '1900-01-01'::timestamp)
    FROM {{ this }}
)
{% endif %}