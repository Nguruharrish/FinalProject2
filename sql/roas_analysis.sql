-- ============================
-- DAILY REVENUE AGGREGATION
-- ============================
WITH daily_orders AS (
    SELECT
        DATE(order_date) AS order_day,
        SUM(order_total) AS total_revenue,
        COUNT(order_id) AS total_orders
    FROM blinkit_orders
    GROUP BY DATE(order_date)
),

-- ============================
-- DAILY MARKETING SPEND
-- ============================
daily_marketing AS (
    SELECT
        DATE(date) AS campaign_day,
        SUM(spend) AS total_spend,
        SUM(impressions) AS total_impressions,
        SUM(clicks) AS total_clicks,
        SUM(conversions) AS total_conversions
    FROM blinkit_marketing_performance
    GROUP BY DATE(date)
),

-- ============================
-- MASTER ROAS VIEW
-- ============================
master_roas AS (
    SELECT
        m.campaign_day AS date,
        COALESCE(o.total_revenue, 0) AS revenue,
        COALESCE(m.total_spend, 0) AS spend,
        COALESCE(m.total_impressions, 0) AS impressions,
        COALESCE(m.total_clicks, 0) AS clicks,
        COALESCE(m.total_conversions, 0) AS conversions,
        o.total_orders,

        CASE
            WHEN COALESCE(m.total_spend, 0) = 0 THEN NULL
            ELSE ROUND(COALESCE(o.total_revenue, 0) / m.total_spend, 2)
        END AS roas

    FROM daily_marketing m
    LEFT JOIN daily_orders o
        ON m.campaign_day = o.order_day
)

-- ============================
-- FINAL OUTPUT
-- ============================
SELECT *
FROM master_roas
ORDER BY date;
