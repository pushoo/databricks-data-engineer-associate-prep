# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 14: Columns, rows and arrays

# COMMAND ----------

from pyspark.sql import functions as F
c = spark.table("freshcart.silver.customers")
display(c.limit(3))

# COMMAND ----------

cols = (c
    .withColumn("email_domain", F.split("email", "@").getItem(1))
    .withColumn("name_parts", F.split("full_name", " "))
    .withColumn("first_name", F.col("name_parts")[0])
    .withColumnRenamed("signup_date", "joined_on")
    .drop("name_parts"))
display(cols.limit(3))

# COMMAND ----------

toronto = cols.filter((F.col("city") == "Toronto") & F.col("email").isNotNull())
print(c.count(), toronto.count())

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT customer_id,
# MAGIC        split(full_name, ' ')[0]       AS first_name,
# MAGIC        split_part(email, '@', 2)      AS email_domain,
# MAGIC        signup_date                    AS joined_on
# MAGIC FROM freshcart.silver.customers
# MAGIC WHERE city = 'Toronto' AND email IS NOT NULL
# MAGIC LIMIT 3

# COMMAND ----------

# MAGIC %md
# MAGIC Arrays: build one with `collect_list`, measure it with `size`, and take it apart again with `explode`.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW customer_products AS
# MAGIC SELECT customer_id, collect_set(product_id) AS products
# MAGIC FROM freshcart.silver.order_items
# MAGIC GROUP BY customer_id

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT customer_id, size(products) AS n_products, products
# MAGIC FROM customer_products ORDER BY n_products DESC LIMIT 3

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT customer_id, explode(products) AS product_id
# MAGIC FROM customer_products WHERE customer_id = 2
