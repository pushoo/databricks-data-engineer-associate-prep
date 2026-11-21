"""Change one Spark setting, measure again.

Supports episode 20. The exam guide names four kinds of settings:

  spark.sql.shuffle.partitions          partitions after a join or groupBy
  spark.default.parallelism             default partition count for RDD operations
  spark.sql.autoBroadcastJoinThreshold  largest table Spark will broadcast in a join
  spark.executor.memory / spark.driver.memory

The first and third can be changed while Spark is running, and this script does
that. Memory and default parallelism are fixed when Spark starts, so they are
passed in when the session is built (see get_spark below).

    python local-lab/04_spark_settings.py

Timings on a laptop are noisy. Look at the direction, not the exact numbers.
"""

import time

from pyspark.sql import functions as F

from spark_session import get_spark

spark = get_spark("04-spark-settings", {
    "spark.driver.memory": "2g",          # start-up setting
    "spark.default.parallelism": "8",     # start-up setting
    "spark.sql.adaptive.enabled": "false" # off so each setting's effect is visible
}, delta=False)

print("driver memory:", spark.conf.get("spark.driver.memory"))
print("default parallelism:", spark.sparkContext.defaultParallelism)

orders = spark.range(2_000_000).select(
    F.col("id").alias("order_id"),
    (F.col("id") % 500).cast("int").alias("customer_id"),
    (F.rand(seed=3) * 100).alias("amount"),
)
customers = spark.range(500).select(
    F.col("id").cast("int").alias("customer_id"),
    F.concat(F.lit("customer_"), F.col("id")).alias("name"),
)


def timed(label, df):
    start = time.perf_counter()
    df.write.format("noop").mode("overwrite").save()  # run the query, keep nothing
    print(f"  {label:<46} {time.perf_counter() - start:5.2f}s")


orders.count()  # warm-up run so the first timing below is not inflated by start-up

# ---- 1. Shuffle partitions ----
# 200 is the open-source default. For a small dataset on one machine that means
# 200 tiny tasks, and the scheduling overhead costs more than the work.
print("\n1. spark.sql.shuffle.partitions (groupBy on 2M rows)")
for partitions in ["200", "8"]:
    spark.conf.set("spark.sql.shuffle.partitions", partitions)
    aggregated = orders.groupBy("customer_id").agg(F.sum("amount").alias("total"))
    print(f"  partitions after the shuffle: {aggregated.rdd.getNumPartitions()}")
    timed(f"shuffle.partitions = {partitions}", aggregated)

# ---- 2. Auto-broadcast join threshold ----
# Default is 10 MB: a table smaller than that is copied to every executor and
# the join needs no shuffle. -1 turns broadcasting off.
print("\n2. spark.sql.autoBroadcastJoinThreshold (join 2M orders to 500 customers)")
for threshold, label in [("-1", "off (-1)"), (str(10 * 1024 * 1024), "10 MB (default)")]:
    spark.conf.set("spark.sql.autoBroadcastJoinThreshold", threshold)
    joined = orders.join(customers, "customer_id")
    plan = joined._jdf.queryExecution().executedPlan().toString()
    join_type = "BroadcastHashJoin" if "BroadcastHashJoin" in plan else "SortMergeJoin"
    timed(f"threshold {label}: {join_type}", joined)

print("\nTo see a full plan yourself: joined.explain()")
spark.stop()
