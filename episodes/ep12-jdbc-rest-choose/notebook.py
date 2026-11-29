# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 12: JDBC, REST and unstructured files, and choosing the right tool
# MAGIC FreshCart lands everything in a bronze table. This notebook shows the three "other" ways data arrives.

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1. A REST API, from a notebook
# MAGIC Call the API with Python, turn the JSON into a DataFrame, and append it to a bronze table.
# MAGIC Free Edition only allows outbound calls to a limited set of trusted domains, so this calls a public GitHub API.

# COMMAND ----------

import requests, json
resp = requests.get("https://api.github.com/repos/apache/spark", timeout=20)
print(resp.status_code)
repo = resp.json()
row = {k: repo[k] for k in ["full_name", "stargazers_count", "forks_count", "open_issues_count", "updated_at"]}
row

# COMMAND ----------

from pyspark.sql import functions as F
df = spark.createDataFrame([row]).withColumn("ingested_at", F.current_timestamp())
df.write.mode("append").saveAsTable("freshcart.bronze.github_repo_stats")
display(spark.table("freshcart.bronze.github_repo_stats"))

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2. A database over JDBC
# MAGIC The pattern the exam expects. Free Edition has no database to connect to, so this cell is for reading, not running.
# MAGIC ```python
# MAGIC orders_db = (spark.read.format("jdbc")
# MAGIC     .option("url", "jdbc:postgresql://db.example.com:5432/shop")
# MAGIC     .option("dbtable", "public.orders")
# MAGIC     .option("user", dbutils.secrets.get("shop", "user"))
# MAGIC     .option("password", dbutils.secrets.get("shop", "password"))
# MAGIC     .load())
# MAGIC orders_db.write.mode("append").saveAsTable("freshcart.bronze.orders_db")
# MAGIC ```
# MAGIC Credentials come from a secret scope, never from the notebook. Schedule the notebook with a Lakeflow Job.

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3. Unstructured files: binaryFile
# MAGIC Every file becomes one row: path, modification time, length and the raw bytes in `content`.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT path, modificationTime, length
# MAGIC FROM read_files('/Volumes/freshcart/raw/landing/products/', format => 'binaryFile')

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE freshcart.bronze.raw_files AS
# MAGIC SELECT path, modificationTime, length, content
# MAGIC FROM read_files('/Volumes/freshcart/raw/landing/orders/', format => 'binaryFile')

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT path, length FROM freshcart.bronze.raw_files ORDER BY path
