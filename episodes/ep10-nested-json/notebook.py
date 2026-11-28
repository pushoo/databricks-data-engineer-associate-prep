# Databricks notebook source
# MAGIC %md
# MAGIC # Episode 10: JSON and nested data
# MAGIC Structs, arrays, explode, JSON strings, and a flat silver table.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW orders_nested AS
# MAGIC SELECT * EXCEPT (_rescued_data)
# MAGIC FROM read_files('/Volumes/freshcart/raw/landing/orders/orders_batch_001.json', format => 'json')

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE orders_nested

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, delivery, items FROM orders_nested ORDER BY order_id LIMIT 3

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, delivery.city, delivery.express
# MAGIC FROM orders_nested ORDER BY order_id LIMIT 3

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, size(items) AS n_items, items[0] AS first_item, items[0].product_id AS first_product
# MAGIC FROM orders_nested ORDER BY order_id LIMIT 3

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, explode(items) AS item
# MAGIC FROM orders_nested ORDER BY order_id LIMIT 5

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS item_rows
# MAGIC FROM (SELECT explode(items) FROM orders_nested)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, item.product_id, item.quantity, item.unit_price
# MAGIC FROM (SELECT order_id, explode(items) AS item FROM orders_nested)
# MAGIC ORDER BY order_id, product_id LIMIT 5

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, delivery, items
# MAGIC FROM freshcart.bronze.orders ORDER BY CAST(order_id AS INT) LIMIT 2

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, delivery.city FROM freshcart.bronze.orders LIMIT 1

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id,
# MAGIC        delivery:city AS city,
# MAGIC        delivery:express::BOOLEAN AS express,
# MAGIC        items:[0].product_id AS first_product
# MAGIC FROM freshcart.bronze.orders ORDER BY CAST(order_id AS INT) LIMIT 3

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT schema_of_json('[{"product_id": 101, "quantity": 1, "unit_price": 0.59}]') AS inferred

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, from_json(items, 'ARRAY<STRUCT<product_id: INT, quantity: INT, unit_price: DOUBLE>>') AS items
# MAGIC FROM freshcart.bronze.orders ORDER BY CAST(order_id AS INT) LIMIT 2

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE freshcart.silver.order_items AS
# MAGIC SELECT CAST(order_id AS BIGINT) AS order_id,
# MAGIC        CAST(customer_id AS BIGINT) AS customer_id,
# MAGIC        CAST(order_ts AS TIMESTAMP) AS order_ts,
# MAGIC        delivery:city::STRING AS city,
# MAGIC        item.product_id, item.quantity, item.unit_price,
# MAGIC        round(item.quantity * item.unit_price, 2) AS line_total
# MAGIC FROM (SELECT *, explode(from_json(items, 'ARRAY<STRUCT<product_id: INT, quantity: INT, unit_price: DOUBLE>>')) AS item
# MAGIC       FROM freshcart.bronze.orders)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS item_rows FROM freshcart.silver.order_items

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM freshcart.silver.order_items ORDER BY order_id, product_id LIMIT 5

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT p.product_name, sum(i.quantity) AS units, round(sum(i.line_total), 2) AS revenue
# MAGIC FROM freshcart.silver.order_items i
# MAGIC JOIN freshcart.bronze.products p USING (product_id)
# MAGIC GROUP BY p.product_name ORDER BY revenue DESC LIMIT 5
