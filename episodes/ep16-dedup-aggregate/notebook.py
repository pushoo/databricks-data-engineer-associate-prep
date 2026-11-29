# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 16: Deduplication and aggregation

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows, count(DISTINCT order_id) AS orders
# MAGIC FROM freshcart.silver.orders

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, count(*) AS copies
# MAGIC FROM freshcart.silver.orders
# MAGIC GROUP BY order_id HAVING count(*) > 1
# MAGIC ORDER BY order_id

# COMMAND ----------

o = spark.table("freshcart.silver.orders")
print(o.count(), o.distinct().count(), o.dropDuplicates(["order_id"]).count())

# COMMAND ----------

from pyspark.sql import functions as F, Window
w = Window.partitionBy("order_id").orderBy(F.col("order_ts").desc())
dedup = (o.withColumn("rn", F.row_number().over(w))
          .filter("rn = 1").drop("rn"))
dedup.write.mode("overwrite").saveAsTable("freshcart.silver.orders_clean")
print(spark.table("freshcart.silver.orders_clean").count())

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT status,
# MAGIC        count(*)                            AS orders,
# MAGIC        count(DISTINCT customer_id)         AS customers,
# MAGIC        approx_count_distinct(customer_id)  AS customers_approx
# MAGIC FROM freshcart.silver.orders_clean
# MAGIC GROUP BY status ORDER BY orders DESC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT round(avg(line_total), 2) AS avg_line, round(sum(line_total), 2) AS revenue, max(quantity) AS max_qty
# MAGIC FROM freshcart.silver.order_items

# COMMAND ----------

display(spark.table("freshcart.silver.order_items").select("quantity", "unit_price", "line_total").summary())
