# Databricks notebook source
# MAGIC %md
# MAGIC # Episode 9: schema enforcement and evolution
# MAGIC Start the three extra streams first, then land batch 3 with the generator notebook.

# COMMAND ----------

source = "/Volumes/freshcart/raw/landing/orders/"
checkpoints = "/Volumes/freshcart/raw/checkpoints"

def load_orders(table, mode=None, merge_schema=False):
    state = f"{checkpoints}/{table}"
    reader = (spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.schemaLocation", state))
    if mode:
        reader = reader.option("cloudFiles.schemaEvolutionMode", mode)
    writer = (reader.load(source)
        .writeStream
        .option("checkpointLocation", state)
        .option("mergeSchema", str(merge_schema).lower())
        .trigger(availableNow=True))
    writer.toTable(f"freshcart.bronze.{table}").awaitTermination()

# COMMAND ----------

load_orders("orders_rescue", mode="rescue", merge_schema=True)
load_orders("orders_fail", mode="failOnNewColumns", merge_schema=True)
load_orders("orders_none", mode="none", merge_schema=True)

# COMMAND ----------

# MAGIC %md
# MAGIC Now run generate_batch(..., batch_id=3) in the generator notebook. Batch 3 adds coupon_code.

# COMMAND ----------

load_orders("orders")

# COMMAND ----------

load_orders("orders")

# COMMAND ----------

load_orders("orders", merge_schema=True)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT coupon_code, count(*) AS orders
# MAGIC FROM freshcart.bronze.orders
# MAGIC GROUP BY coupon_code ORDER BY orders DESC

# COMMAND ----------

load_orders("orders_rescue", mode="rescue", merge_schema=True)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, _rescued_data
# MAGIC FROM freshcart.bronze.orders_rescue
# MAGIC WHERE _rescued_data IS NOT NULL
# MAGIC ORDER BY CAST(order_id AS INT) LIMIT 3

# COMMAND ----------

load_orders("orders_fail", mode="failOnNewColumns", merge_schema=True)

# COMMAND ----------

load_orders("orders_none", mode="none", merge_schema=True)

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE freshcart.bronze.orders_none
