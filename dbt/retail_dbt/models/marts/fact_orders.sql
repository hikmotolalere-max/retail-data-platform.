SELECT
    o.order_id,
    o.customer_id,
    o.shipping_address_id,
    o.order_date,
    o.status,
    o.total_amount,
    o.created_at,
    o.updated_at,
    c.first_name,
    c.last_name,
    c.email
FROM {{ ref('stg_orders') }} AS o
LEFT JOIN {{ ref('stg_customers') }} AS c
    ON o.customer_id = c.customer_id