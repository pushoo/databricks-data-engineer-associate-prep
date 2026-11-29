# Databricks notebook source
# MAGIC %md
# MAGIC # Check the batch
# MAGIC Reads the task values set by `land_batch` (Ep 24) and the row counts the pipeline produced.

# COMMAND ----------

new_rows = dbutils.jobs.taskValues.get(taskKey="land_batch", key="new_rows", default=0, debugValue=0)
batch_file = dbutils.jobs.taskValues.get(taskKey="land_batch", key="batch_file", default="none", debugValue="none")
print(f"land_batch reported {new_rows} new rows in {batch_file}")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 'orders_bronze' AS dataset, count(*) AS rows FROM freshcart.pipeline.orders_bronze
# MAGIC UNION ALL SELECT 'orders_silver', count(*) FROM freshcart.pipeline.orders_silver
# MAGIC UNION ALL SELECT 'daily_orders', count(*) FROM freshcart.pipeline.daily_orders
