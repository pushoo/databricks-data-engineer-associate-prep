# Databricks notebook source
# MAGIC %md
# MAGIC # Episode 8: Auto Loader basics
# MAGIC Run the stream, run it again, land batch 2 with the generator notebook, run it a third time.

# COMMAND ----------

source = "/Volumes/freshcart/raw/landing/orders/"
state = "/Volumes/freshcart/raw/checkpoints/orders"

def load_orders():
    query = (spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.schemaLocation", state)
        .load(source)
        .writeStream
        .option("checkpointLocation", state)
        .trigger(availableNow=True)
        .toTable("freshcart.bronze.orders"))
    query.awaitTermination()

# COMMAND ----------

load_orders()

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows FROM freshcart.bronze.orders

# COMMAND ----------

display(dbutils.fs.ls(state))

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE freshcart.bronze.orders

# COMMAND ----------

# MAGIC %md
# MAGIC Now run generate_batch(..., batch_id=2) in the generator notebook, then run the three cells below.

# COMMAND ----------

load_orders()

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows FROM freshcart.bronze.orders

# COMMAND ----------

# MAGIC %sql
# MAGIC COPY INTO freshcart.bronze.orders_copy
# MAGIC FROM '/Volumes/freshcart/raw/landing/orders/'
# MAGIC FILEFORMAT = JSON
# MAGIC COPY_OPTIONS ('mergeSchema' = 'true')

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE freshcart.bronze.orders_full AS
# MAGIC SELECT * EXCEPT (_rescued_data), _metadata.file_name AS source_file
# MAGIC FROM read_files('/Volumes/freshcart/raw/landing/orders/', format => 'json')

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT version, operation, operationMetrics.numOutputRows AS rows_written
# MAGIC FROM (DESCRIBE HISTORY freshcart.bronze.orders_full)
# MAGIC ORDER BY version

# COMMAND ----------

typed_state = "/Volumes/freshcart/raw/checkpoints/orders_typed"

(spark.readStream
    .format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.inferColumnTypes", "true")
    .option("cloudFiles.schemaLocation", typed_state)
    .load(source)
    .writeStream
    .option("checkpointLocation", typed_state)
    .trigger(availableNow=True)
    .toTable("freshcart.bronze.orders_typed")
    .awaitTermination())

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE freshcart.bronze.orders_typed
