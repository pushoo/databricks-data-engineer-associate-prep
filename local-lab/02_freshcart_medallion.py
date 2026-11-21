"""FreshCart bronze -> silver -> gold with PySpark and Delta.

Syntax practice for episodes 13 to 16 (cleaning, explode, joins, dedup,
aggregation). In Databricks you would ingest with Auto Loader and build this
as a Lakeflow pipeline; the transformations themselves are the same.

    python project/generate_freshcart.py --out data/raw --batch 1
    python project/generate_freshcart.py --out data/raw --batch 2
    python local-lab/02_freshcart_medallion.py --raw data/raw

Add --format parquet to run without Delta (no jar download needed).
"""

import argparse

from pyspark.sql import functions as F

from spark_session import get_spark

parser = argparse.ArgumentParser()
parser.add_argument("--raw", default="data/raw", help="folder written by generate_freshcart.py")
parser.add_argument("--format", default="delta", choices=["delta", "parquet"],
                    help="table format; parquet runs without the Delta jars")
args = parser.parse_args()

spark = get_spark("02-freshcart-medallion", delta=(args.format == "delta"))
for table in ["bronze_orders", "silver_orders", "silver_order_items",
              "silver_customers", "gold_revenue_by_category"]:
    spark.sql(f"DROP TABLE IF EXISTS {table}")

# ---------- Bronze: raw data as it arrived, plus where it came from ----------
bronze_orders = (
    spark.read.json(f"{args.raw}/orders")
    .withColumn("source_file", F.col("_metadata.file_name"))
)
bronze_orders.write.format(args.format).saveAsTable("bronze_orders")
customers_raw = spark.read.option("header", True).csv(f"{args.raw}/customers")
products = spark.read.option("header", True).option("inferSchema", True).csv(f"{args.raw}/products")

# ---------- Silver: deduplicate, fix types, flatten ----------
silver_orders = (
    spark.table("bronze_orders")
    .dropDuplicates(["order_id"])                        # the source sent some orders twice
    .withColumn("order_ts", F.to_timestamp("order_ts"))  # text -> timestamp
    .withColumn("delivery_city", F.col("delivery.city")) # nested field -> column
    .withColumn("is_express", F.col("delivery.express"))
    .drop("delivery", "source_file")
)
silver_orders.write.format(args.format).saveAsTable("silver_orders")

# One row per item: explode the array, then pull fields out of the struct.
silver_order_items = (
    silver_orders
    .select("order_id", "customer_id", "status", F.explode("items").alias("item"))
    .select(
        "order_id", "customer_id", "status",
        F.col("item.product_id").alias("product_id"),
        F.col("item.quantity").alias("quantity"),
        F.col("item.unit_price").alias("unit_price"),
    )
    .withColumn("line_total", F.round(F.col("quantity") * F.col("unit_price"), 2))
)
silver_order_items.write.format(args.format).saveAsTable("silver_order_items")

# Customers: empty email -> null, trim and lower-case, tidy city, parse three date formats.
silver_customers = (
    customers_raw
    .withColumn("customer_id", F.col("customer_id").cast("int"))
    .withColumn("email", F.lower(F.trim("email")))
    .withColumn("email", F.when(F.col("email") == "", None).otherwise(F.col("email")))
    .withColumn("city", F.initcap("city"))
    .withColumn("signup_date", F.coalesce(
        F.try_to_timestamp("signup_date", F.lit("yyyy-MM-dd")),
        F.try_to_timestamp("signup_date", F.lit("dd/MM/yyyy")),
        F.try_to_timestamp("signup_date", F.lit("MMM dd, yyyy")),
    ).cast("date"))
)
silver_customers.write.format(args.format).saveAsTable("silver_customers")

# ---------- Gold: a business answer ----------
# products is tiny, so broadcast it: every executor gets a copy and no shuffle is needed.
gold = (
    spark.table("silver_order_items")
    .filter(F.col("status") != "cancelled")
    .join(F.broadcast(products), "product_id", "inner")
    .groupBy("category")
    .agg(
        F.round(F.sum("line_total"), 2).alias("revenue"),
        F.countDistinct("order_id").alias("orders"),
        F.approx_count_distinct("customer_id").alias("approx_customers"),
    )
    .orderBy(F.desc("revenue"))
)
gold.write.format(args.format).saveAsTable("gold_revenue_by_category")

# ---------- What happened ----------
bronze_n = spark.table("bronze_orders").count()
silver_n = spark.table("silver_orders").count()
print(f"\nbronze_orders: {bronze_n} rows   silver_orders: {silver_n} rows "
      f"({bronze_n - silver_n} duplicates removed)")
print("Columns found in the raw orders:", ", ".join(spark.table("bronze_orders").columns))

missing = spark.table("silver_customers").filter("email IS NULL").count()
bad_dates = spark.table("silver_customers").filter("signup_date IS NULL").count()
print(f"silver_customers: {missing} missing emails kept as NULL, {bad_dates} unparsed dates")

print("\ngold_revenue_by_category:")
spark.table("gold_revenue_by_category").show()

spark.stop()
