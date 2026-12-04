
SELECT
    payment_method,
    COUNT(*) AS total_payments,
    SUM(
        CASE
            WHEN payment_status = 'successful' THEN 1
            ELSE 0
        END
    ) AS successful_payments,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN payment_status = 'successful' THEN 1
                ELSE 0
            END
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS success_rate_percentage
FROM analytics.fact_payments
GROUP BY payment_method
ORDER BY success_rate_percentage DESC;