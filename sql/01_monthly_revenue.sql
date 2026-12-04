WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', order_date)::date AS revenue_month,
        SUM(total_amount) AS total_revenue
    FROM analytics.fact_orders
    WHERE status != 'cancelled'
    GROUP BY DATE_TRUNC('month', order_date)
)

SELECT
    revenue_month,
    total_revenue,
    LAG(total_revenue) OVER (
        ORDER BY revenue_month
    ) AS previous_month_revenue,
    total_revenue - LAG(total_revenue) OVER (
        ORDER BY revenue_month
    ) AS revenue_difference
FROM monthly_revenue
ORDER BY revenue_month;