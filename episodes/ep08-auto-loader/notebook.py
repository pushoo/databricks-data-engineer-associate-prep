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

# COMMAND ----------

# MAGIC %md
# MAGIC ### File detection modes (added 28 Nov 2026, exam objective)
# MAGIC
# MAGIC | Mode | How it finds new files | Setup | When |
# MAGIC |---|---|---|---|
# MAGIC | Directory listing (default) | Lists the input folder on every run | None beyond read access | Small to medium folders, quick start |
# MAGIC | File notification | Reads cloud storage events from a queue | Cloud permissions, or file events on a Unity Catalog external location | Large folders, many files; Databricks recommends it with file events |
# MAGIC
# MAGIC You can switch modes across restarts and keep exactly-once processing. The options are shown below for reference only:
# MAGIC Free Edition reads from a managed volume, so this notebook stays on directory listing.
# MAGIC
# MAGIC ```python
# MAGIC .option("cloudFiles.useManagedFileEvents", "true")   # file notification with file events (recommended)
# MAGIC .option("cloudFiles.useNotifications", "true")       # classic file notification mode
# MAGIC ```
