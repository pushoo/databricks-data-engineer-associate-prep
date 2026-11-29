# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 19: Data quality
# MAGIC Pipeline expectations are in the `freshcart_pipeline` graph. Here: table constraints on a Delta table.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE freshcart.silver.customers_dq AS SELECT * FROM freshcart.silver.customers

# COMMAND ----------

# MAGIC %sql
# MAGIC ALTER TABLE freshcart.silver.customers_dq ALTER COLUMN customer_id SET NOT NULL

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO freshcart.silver.customers_dq (customer_id, full_name) VALUES (NULL, 'Test Customer')

# COMMAND ----------

# MAGIC %sql
# MAGIC ALTER TABLE freshcart.silver.customers_dq ADD CONSTRAINT positive_id CHECK (customer_id > 0)

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO freshcart.silver.customers_dq (customer_id, full_name) VALUES (-5, 'Test Customer')

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TBLPROPERTIES freshcart.silver.customers_dq ('delta.constraints.positive_id')

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows FROM freshcart.silver.customers_dq
