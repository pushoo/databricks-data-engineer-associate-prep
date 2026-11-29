-- FreshCart pipeline: bronze, silver, gold (Lakeflow Spark Declarative Pipelines)

CREATE OR REFRESH STREAMING TABLE orders_bronze
COMMENT 'Raw orders, loaded incrementally from the landing volume'
AS SELECT *, _metadata.file_name AS source_file
FROM STREAM read_files('/Volumes/freshcart/raw/landing/orders/', format => 'json');

CREATE OR REFRESH STREAMING TABLE orders_silver (
  CONSTRAINT valid_order_id EXPECT (order_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  CONSTRAINT known_coupon EXPECT (coupon_code IS NULL OR coupon_code IN ('WELCOME10', 'FRESH5')) ON VIOLATION DROP ROW,
  CONSTRAINT not_cancelled EXPECT (status <> 'cancelled')
)
COMMENT 'Typed orders with data quality rules'
AS SELECT CAST(order_id AS BIGINT) AS order_id,
          CAST(customer_id AS BIGINT) AS customer_id,
          to_timestamp(order_ts) AS order_ts,
          lower(status) AS status,
          coupon_code
FROM STREAM(orders_bronze);

CREATE OR REFRESH MATERIALIZED VIEW daily_orders
COMMENT 'Orders per day and status'
AS SELECT CAST(order_ts AS DATE) AS order_date, status, count(*) AS orders
FROM orders_silver
GROUP BY ALL;
