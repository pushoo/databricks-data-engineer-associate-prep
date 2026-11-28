# Databricks notebook source
# MAGIC %md
# MAGIC # Episode 6: ingestion patterns
# MAGIC Batch load with read_files and CREATE TABLE AS SELECT. Start with one orders file in the volume.

# COMMAND ----------

# MAGIC %sql
# MAGIC LIST '/Volumes/freshcart/raw/landing/orders/'

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM read_files('/Volumes/freshcart/raw/landing/products/', format => 'csv', header => true)
# MAGIC LIMIT 5

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE freshcart.bronze.products AS
# MAGIC SELECT * EXCEPT (_rescued_data)
# MAGIC FROM read_files('/Volumes/freshcart/raw/landing/products/', format => 'csv', header => true)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows FROM freshcart.bronze.products

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE freshcart.bronze.orders_full AS
# MAGIC SELECT * EXCEPT (_rescued_data), _metadata.file_name AS source_file
# MAGIC FROM read_files('/Volumes/freshcart/raw/landing/orders/', format => 'json')

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT source_file, count(*) AS rows
# MAGIC FROM freshcart.bronze.orders_full
# MAGIC GROUP BY source_file ORDER BY source_file
