# Databricks notebook source
# MAGIC %md
# MAGIC # Backfill one batch
# MAGIC The nested task of the **For each** task (Ep 22). Runs once per batch ID in the input list.

# COMMAND ----------

dbutils.widgets.text("batch_id", "4")
batch_id = int(dbutils.widgets.get("batch_id"))

# COMMAND ----------

from freshcart_gen import generate_batch
LANDING = "/Volumes/freshcart/raw/landing"
paths = generate_batch(LANDING, batch_id=batch_id)
print(f"batch {batch_id}:", paths[-1])
