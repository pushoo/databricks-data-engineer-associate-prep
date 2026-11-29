-- SQL task for freshcart_daily (Ep 21). Runs on the SQL warehouse.
SELECT order_date, status, orders
FROM freshcart.pipeline.daily_orders
ORDER BY order_date DESC, status
LIMIT 20;
