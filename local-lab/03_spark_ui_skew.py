"""A skewed join to inspect in the Spark UI.

Supports episode 30. Free Edition is serverless, and serverless has no Spark
UI, so this is where you learn to read it.

    python local-lab/03_spark_ui_skew.py

While the script waits, open http://localhost:4040 and look at:
  Jobs   -> the join job -> its stages
  Stages -> the stage with the most shuffle read -> "Summary Metrics":
            compare Median with Max for Duration and Shuffle Read Size.
            A Max far above the Median is the signature of data skew.
  SQL / DataFrame -> the query plan, where the join shows as SortMergeJoin.

Adaptive Query Execution and broadcast joins are switched off here on purpose.
Both would hide the problem, which is exactly what they are for.
"""

import argparse

from pyspark.sql import functions as F

from spark_session import get_spark

parser = argparse.ArgumentParser()
parser.add_argument("--rows", type=int, default=3_000_000, help="number of orders")
parser.add_argument("--no-wait", action="store_true", help="exit without waiting for Enter")
args = parser.parse_args()

spark = get_spark("03-spark-ui-skew", {
    "spark.sql.adaptive.enabled": "false",          # AQE can split skewed partitions
    "spark.sql.autoBroadcastJoinThreshold": "-1",   # force a shuffle join
    "spark.sql.shuffle.partitions": "16",
}, delta=False)

# 40% of orders belong to customer 1; the rest are spread over 499 customers.
orders = spark.range(args.rows).select(
    F.col("id").alias("order_id"),
    F.when(F.rand(seed=7) < 0.40, F.lit(1))
     .otherwise((F.rand(seed=11) * 499 + 2).cast("int")).alias("customer_id"),
    (F.rand(seed=3) * 100).alias("amount"),
)
customers = spark.range(1, 501).select(
    F.col("id").cast("int").alias("customer_id"),
    F.concat(F.lit("customer_"), F.col("id")).alias("name"),
)

print("\nRows per shuffle partition if we partition orders by customer_id:")
(orders.repartition(16, "customer_id")
       .groupBy(F.spark_partition_id().alias("partition"))
       .count().orderBy(F.desc("count")).show(16))

spark.sparkContext.setJobDescription("Skewed join: orders x customers")
result = (
    orders.join(customers, "customer_id")
    .groupBy("name")
    .agg(F.count("*").alias("orders"), F.round(F.sum("amount"), 2).alias("revenue"))
    .orderBy(F.desc("orders"))
)
print("Top customers after the join:")
result.show(5)

print("Spark UI:", spark.sparkContext.uiWebUrl)
if not args.no_wait:
    input("Explore the Spark UI, then press Enter here to stop Spark... ")
spark.stop()
