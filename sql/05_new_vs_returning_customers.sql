WITH customer_first_order AS (
    SELECT
        customer_id,
        MIN(DATE_TRUNC('month', order_date)) AS first_order_month
    FROM analytics.fact_orders
    WHERE status != 'cancelled'
    GROUP BY customer_id
),

monthly_customer_activity AS (
    SELECT
        DATE_TRUNC('month', order_date) AS activity_month,
        customer_id
    FROM analytics.fact_orders
    WHERE status != 'cancelled'
    GROUP BY
        DATE_TRUNC('month', order_date),
        customer_id
)

SELECT
    m.activity_month,
    COUNT(*) FILTER (
        WHERE f.first_order_month = m.activity_month
    ) AS new_customers,
    COUNT(*) FILTER (
        WHERE f.first_order_month < m.activity_month
    ) AS returning_customers
FROM monthly_customer_activity m
JOIN customer_first_order f
    ON m.customer_id = f.customer_id
GROUP BY m.activity_month
ORDER BY m.activity_month;