# Databricks notebook source
# MAGIC %md
# MAGIC # Ep 13: Bronze to silver
# MAGIC Customers arrived with missing emails, mixed case, stray spaces, lower-case cities and signup dates in three formats.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT customer_id, full_name, email, city, signup_date
# MAGIC FROM freshcart.bronze.customers
# MAGIC WHERE customer_id IN (3, 7, 9, 12, 25, 31)
# MAGIC ORDER BY customer_id

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows,
# MAGIC        count(email) AS emails_not_null,
# MAGIC        count_if(trim(email) = '') AS emails_blank,
# MAGIC        count(DISTINCT city) AS distinct_cities
# MAGIC FROM freshcart.bronze.customers

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE freshcart.silver.customers AS
# MAGIC SELECT CAST(customer_id AS BIGINT)            AS customer_id,
# MAGIC        trim(full_name)                        AS full_name,
# MAGIC        nullif(lower(trim(email)), '')         AS email,
# MAGIC        initcap(trim(city))                    AS city,
# MAGIC        coalesce(try_to_date(signup_date, 'yyyy-MM-dd'),
# MAGIC                 try_to_date(signup_date, 'dd/MM/yyyy'),
# MAGIC                 try_to_date(signup_date, 'MMM d, yyyy')) AS signup_date
# MAGIC FROM freshcart.bronze.customers
# MAGIC WHERE customer_id IS NOT NULL

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows,
# MAGIC        count(email) AS emails_not_null,
# MAGIC        count(DISTINCT city) AS distinct_cities,
# MAGIC        count(signup_date) AS dates_parsed
# MAGIC FROM freshcart.silver.customers

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM freshcart.silver.customers WHERE customer_id IN (3, 7, 9, 12, 25, 31) ORDER BY customer_id

# COMMAND ----------

# MAGIC %md
# MAGIC The same cleanup in PySpark, for orders: cast the strings Auto Loader stored, and drop rows without an order id.

# COMMAND ----------

from pyspark.sql import functions as F
bronze = spark.table("freshcart.bronze.orders")
silver = (bronze
    .withColumn("order_id", F.col("order_id").cast("bigint"))
    .withColumn("customer_id", F.col("customer_id").cast("bigint"))
    .withColumn("order_ts", F.to_timestamp("order_ts"))
    .withColumn("status", F.lower(F.trim("status")))
    .dropna(subset=["order_id"])
    .select("order_id", "customer_id", "order_ts", "status", "coupon_code"))
silver.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable("freshcart.silver.orders")
spark.table("freshcart.silver.orders").printSchema()

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT count(*) AS rows FROM freshcart.silver.orders
