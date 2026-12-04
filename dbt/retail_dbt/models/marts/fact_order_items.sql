SELECT
    oi.order_item_id,
    oi.order_id,
    o.customer_id,
    oi.product_id,
    p.category_id,
    o.order_date,
    oi.quantity,
    oi.unit_price,
    oi.discount_pct,
    oi.quantity * oi.unit_price AS gross_revenue,
    oi.created_at,
    oi.updated_at
FROM {{ ref('stg_order_items') }} AS oi
LEFT JOIN {{ ref('stg_orders') }} AS o
    ON oi.order_id = o.order_id
LEFT JOIN {{ ref('stg_products') }} AS p
    ON oi.product_id = p.product_id