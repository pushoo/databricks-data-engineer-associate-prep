# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 18: Gold layer objects
# MAGIC One source, four objects: a table, a view, a materialized view and a streaming table. Then add one row and watch which ones notice.

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP SCHEMA IF EXISTS freshcart.gold CASCADE;
# MAGIC CREATE SCHEMA freshcart.gold;
# MAGIC CREATE TABLE freshcart.gold.sales AS
# MAGIC SELECT order_id, product_id, line_total FROM freshcart.silver.order_items

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE freshcart.gold.revenue_table AS
# MAGIC SELECT count(*) AS lines, round(sum(line_total), 2) AS revenue FROM freshcart.gold.sales

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE VIEW freshcart.gold.revenue_view AS
# MAGIC SELECT count(*) AS lines, round(sum(line_total), 2) AS revenue FROM freshcart.gold.sales

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE MATERIALIZED VIEW freshcart.gold.revenue_mv AS
# MAGIC SELECT count(*) AS lines, round(sum(line_total), 2) AS revenue FROM freshcart.gold.sales

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE STREAMING TABLE freshcart.gold.sales_stream AS
# MAGIC SELECT * FROM STREAM freshcart.gold.sales

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 'table' AS object, * FROM freshcart.gold.revenue_table
# MAGIC UNION ALL SELECT 'view', * FROM freshcart.gold.revenue_view
# MAGIC UNION ALL SELECT 'materialized view', * FROM freshcart.gold.revenue_mv
# MAGIC UNION ALL SELECT 'streaming table', count(*), round(sum(line_total), 2) FROM freshcart.gold.sales_stream

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO freshcart.gold.sales VALUES (9999, 114, 100.00)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 'table' AS object, * FROM freshcart.gold.revenue_table
# MAGIC UNION ALL SELECT 'view', * FROM freshcart.gold.revenue_view
# MAGIC UNION ALL SELECT 'materialized view', * FROM freshcart.gold.revenue_mv
# MAGIC UNION ALL SELECT 'streaming table', count(*), round(sum(line_total), 2) FROM freshcart.gold.sales_stream

# COMMAND ----------

# MAGIC %sql
# MAGIC REFRESH MATERIALIZED VIEW freshcart.gold.revenue_mv;
# MAGIC REFRESH STREAMING TABLE freshcart.gold.sales_stream

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 'table' AS object, * FROM freshcart.gold.revenue_table
# MAGIC UNION ALL SELECT 'view', * FROM freshcart.gold.revenue_view
# MAGIC UNION ALL SELECT 'materialized view', * FROM freshcart.gold.revenue_mv
# MAGIC UNION ALL SELECT 'streaming table', count(*), round(sum(line_total), 2) FROM freshcart.gold.sales_stream
