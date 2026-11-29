# Databricks notebook source
# MAGIC %md
# MAGIC # No new data
# MAGIC The `else` branch of the If/else task (Ep 22). Runs when `land_batch` added no rows.

# COMMAND ----------

print("No new rows in this batch. Skipping the pipeline update.")
