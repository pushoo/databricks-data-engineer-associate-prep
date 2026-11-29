# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 20: Spark settings on serverless
# MAGIC Serverless manages the cluster for you. A few session settings can still be changed; most cannot.

# COMMAND ----------

print(spark.conf.get("spark.sql.shuffle.partitions"))

# COMMAND ----------

spark.conf.set("spark.sql.shuffle.partitions", "8")
print(spark.conf.get("spark.sql.shuffle.partitions"))

# COMMAND ----------

spark.conf.set("spark.executor.memory", "8g")
