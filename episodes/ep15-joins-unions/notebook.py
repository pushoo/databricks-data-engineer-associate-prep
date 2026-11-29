# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 15: Joins and unions

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT p.category, round(sum(i.line_total), 2) AS revenue
# MAGIC FROM freshcart.silver.order_items i
# MAGIC JOIN freshcart.bronze.products p ON i.product_id = p.product_id
# MAGIC GROUP BY p.category ORDER BY revenue DESC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS customers_without_orders
# MAGIC FROM freshcart.silver.customers c
# MAGIC LEFT JOIN freshcart.silver.orders o ON c.customer_id = o.customer_id
# MAGIC WHERE o.order_id IS NULL

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW returns AS
# MAGIC SELECT * FROM VALUES (2, 101, 1), (2, 113, 1), (5, 109, 2) AS t(order_id, product_id, qty_returned)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT i.order_id, i.product_id, i.quantity, r.qty_returned
# MAGIC FROM freshcart.silver.order_items i
# MAGIC JOIN returns r ON i.order_id = r.order_id AND i.product_id = r.product_id
# MAGIC ORDER BY i.order_id, i.product_id

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS combinations
# MAGIC FROM freshcart.bronze.products CROSS JOIN (SELECT DISTINCT city FROM freshcart.silver.customers)

# COMMAND ----------

from pyspark.sql import functions as F
items = spark.table("freshcart.silver.order_items")
products = spark.table("freshcart.bronze.products")
joined = items.join(F.broadcast(products), "product_id")
joined.explain()

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT city FROM freshcart.silver.customers WHERE customer_id <= 3
# MAGIC UNION
# MAGIC SELECT city FROM freshcart.silver.customers WHERE customer_id BETWEEN 2 AND 4

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT city FROM freshcart.silver.customers WHERE customer_id <= 3
# MAGIC UNION ALL
# MAGIC SELECT city FROM freshcart.silver.customers WHERE customer_id BETWEEN 2 AND 4

# COMMAND ----------

a = spark.createDataFrame([("C1", "Toronto")], ["customer_code", "city"])
b = spark.createDataFrame([("Calgary", "C2")], ["city", "customer_code"])
display(a.union(b))

# COMMAND ----------

display(a.unionByName(b))
