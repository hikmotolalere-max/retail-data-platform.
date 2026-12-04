SELECT
    address_id,
    customer_id,
    address_type,
    address_line,
    state,
    city,
    country,
    postal_code,
    is_default,
    created_at,
    updated_at
FROM {{ source('retail_source', 'addresses') }}
