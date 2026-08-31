-- E-Commerce Customer Segmentation | PostgreSQL-style SQL
-- The query creates customer-level behavioural features from transactions.

WITH customer_metrics AS (
    SELECT
        customer_id,
        COUNT(*) AS frequency,
        SUM(net_revenue) AS monetary,
        AVG(net_revenue) AS avg_order_value,
        AVG(discount_pct) AS avg_discount,
        COUNT(DISTINCT product_category) AS categories,
        AVG(CASE WHEN channel = 'App' THEN 1.0 ELSE 0.0 END) AS app_share,
        MAX(day) AS last_purchase_day
    FROM transactions
    GROUP BY customer_id
)
SELECT
    customer_id,
    731 - last_purchase_day AS recency,
    frequency,
    ROUND(monetary, 2) AS monetary,
    ROUND(avg_order_value, 2) AS avg_order_value,
    ROUND(avg_discount, 2) AS avg_discount,
    categories,
    ROUND(app_share, 3) AS app_share
FROM customer_metrics;
