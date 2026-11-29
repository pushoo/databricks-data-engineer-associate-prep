# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 17: Lakeflow Spark Declarative Pipelines
# MAGIC The pipeline `freshcart_pipeline` writes three datasets into `freshcart.pipeline`. Query them like any table.

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES IN freshcart.pipeline

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 'orders_bronze' AS dataset, count(*) AS rows FROM freshcart.pipeline.orders_bronze
# MAGIC UNION ALL SELECT 'orders_silver', count(*) FROM freshcart.pipeline.orders_silver
# MAGIC UNION ALL SELECT 'daily_orders', count(*) FROM freshcart.pipeline.daily_orders

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM freshcart.pipeline.daily_orders ORDER BY order_date, status
