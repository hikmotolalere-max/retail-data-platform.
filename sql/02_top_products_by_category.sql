WITH product_revenue AS (
    SELECT
        c.category_name,
        p.product_name,
        SUM(oi.quantity * oi.unit_price) AS total_revenue
    FROM analytics.fact_order_items oi
    JOIN analytics.dim_products p
        ON oi.product_id = p.product_id
    JOIN analytics.stg_categories c
        ON p.category_id = c.category_id
    GROUP BY
        c.category_name,
        p.product_name
),

ranked_products AS (
    SELECT
        category_name,
        product_name,
        total_revenue,
        ROW_NUMBER() OVER (
            PARTITION BY category_name
            ORDER BY total_revenue DESC
        ) AS product_rank
    FROM product_revenue
)

SELECT *
FROM ranked_products
WHERE product_rank <= 5
ORDER BY category_name, product_rank;