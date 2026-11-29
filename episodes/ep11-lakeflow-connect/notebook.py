# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 11: Lakeflow Connect
# MAGIC The suppliers table was created with the **Create or modify table** upload page (a standard connector for local files). Check what it made.

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE DETAIL freshcart.bronze.suppliers

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM freshcart.bronze.suppliers ORDER BY supplier_id, product_id

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW CONNECTIONS
