WITH customer_spending AS (
    SELECT
        c.customer_id,
        c.first_name,
        c.last_name,
        COUNT(o.order_id) AS total_orders,
        COALESCE(SUM(o.total_amount), 0) AS lifetime_value
    FROM analytics.dim_customers c
    LEFT JOIN analytics.fact_orders o
        ON c.customer_id = o.customer_id
        AND o.status != 'cancelled'
    GROUP BY
        c.customer_id,
        c.first_name,
        c.last_name
)

SELECT
    customer_id,
    first_name,
    last_name,
    total_orders,
    lifetime_value,
    CASE
        WHEN lifetime_value >= 500000 THEN 'Gold'
        WHEN lifetime_value >= 200000 THEN 'Silver'
        ELSE 'Bronze'
    END AS customer_tier
FROM customer_spending
ORDER BY lifetime_value DESC;