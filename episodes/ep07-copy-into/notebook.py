# Databricks notebook source
# MAGIC %md
# MAGIC # Episode 7: COPY INTO
# MAGIC Run each COPY INTO cell twice. The second run loads nothing.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS freshcart.bronze.customers

# COMMAND ----------

# MAGIC %sql
# MAGIC COPY INTO freshcart.bronze.customers
# MAGIC FROM '/Volumes/freshcart/raw/landing/customers/'
# MAGIC FILEFORMAT = CSV
# MAGIC FORMAT_OPTIONS ('header' = 'true', 'inferSchema' = 'true')
# MAGIC COPY_OPTIONS ('mergeSchema' = 'true')

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT customer_id, full_name, city, signup_date
# MAGIC FROM freshcart.bronze.customers
# MAGIC ORDER BY customer_id LIMIT 5

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS freshcart.bronze.orders_copy

# COMMAND ----------

# MAGIC %sql
# MAGIC COPY INTO freshcart.bronze.orders_copy
# MAGIC FROM '/Volumes/freshcart/raw/landing/orders/'
# MAGIC FILEFORMAT = JSON
# MAGIC COPY_OPTIONS ('mergeSchema' = 'true')

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE freshcart.bronze.orders_copy

# COMMAND ----------

# MAGIC %sql
# MAGIC COPY INTO freshcart.bronze.orders_copy
# MAGIC FROM '/Volumes/freshcart/raw/landing/orders/'
# MAGIC FILEFORMAT = JSON
# MAGIC COPY_OPTIONS ('mergeSchema' = 'true', 'force' = 'true')

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows, count(DISTINCT order_id) AS distinct_orders
# MAGIC FROM freshcart.bronze.orders_copy

# COMMAND ----------

# MAGIC %sql
# MAGIC RESTORE TABLE freshcart.bronze.orders_copy TO VERSION AS OF 1

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows FROM freshcart.bronze.orders_copy

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS freshcart.bronze.orders_slim

# COMMAND ----------

# MAGIC %sql
# MAGIC COPY INTO freshcart.bronze.orders_slim
# MAGIC FROM (SELECT order_id::BIGINT AS order_id,
# MAGIC              customer_id::BIGINT AS customer_id,
# MAGIC              status,
# MAGIC              order_ts::TIMESTAMP AS order_ts
# MAGIC       FROM '/Volumes/freshcart/raw/landing/orders/')
# MAGIC FILEFORMAT = JSON
# MAGIC PATTERN = 'orders_batch_*.json'
# MAGIC COPY_OPTIONS ('mergeSchema' = 'true')

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM freshcart.bronze.orders_slim ORDER BY order_id LIMIT 3
