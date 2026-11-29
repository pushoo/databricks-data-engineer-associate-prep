"""Disk spill to inspect in the Spark UI.

Supports episode 30, together with 03_spark_ui_skew.py. A sort of 6 million rows
runs with very little execution memory, so Spark has to write part of its work
to disk.

    python local-lab/05_spark_ui_spill.py

While the script waits, open http://localhost:4040 and look at:
  Stages -> the stage that sorts (the last one) -> "Spill (Memory)" and
            "Spill (Disk)" in the stage summary. Any non-zero spill means
            the data did not fit in execution memory.
  Then run it again with --partitions 64: the same data in smaller
            partitions fits in memory and the spill disappears.

Measured on 4 local cores, Spark 4.2, 1 GB driver, 6 million rows:
  --partitions 4  (default here): 600 MB spilled from memory, 505 MB to disk
  --partitions 64:                no spill
"""

import argparse
import json
import urllib.request

from pyspark.sql import SparkSession, functions as F

parser = argparse.ArgumentParser()
parser.add_argument("--rows", type=int, default=6_000_000)
parser.add_argument("--memory-fraction", default="0.1", help="spark.memory.fraction (default Spark value is 0.6)")
parser.add_argument("--partitions", default="4", help="spark.sql.shuffle.partitions")
parser.add_argument("--no-wait", action="store_true", help="exit without waiting for Enter")
args = parser.parse_args()

spark = (
    SparkSession.builder.master("local[4]").appName("05-spark-ui-spill")
    .config("spark.driver.memory", "1g")
    .config("spark.memory.fraction", args.memory_fraction)
    .config("spark.sql.adaptive.enabled", "false")
    .config("spark.sql.shuffle.partitions", args.partitions)
    .getOrCreate()
)

orders = spark.range(args.rows).select(
    F.col("id").alias("order_id"),
    (F.rand(seed=1) * 1_000_000).alias("amount"),
    F.sha2(F.col("id").cast("string"), 256).alias("note"),
)

spark.sparkContext.setJobDescription("Sort with little execution memory")
orders.orderBy("amount").write.mode("overwrite").format("noop").save()

sc = spark.sparkContext
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
stages = json.load(opener.open(f"{sc.uiWebUrl}/api/v1/applications/{sc.applicationId}/stages"))
for s in sorted(stages, key=lambda s: s["stageId"]):
    print(f"stage {s['stageId']}: spill memory {s['memoryBytesSpilled'] / 1e6:.0f} MB, "
          f"spill disk {s['diskBytesSpilled'] / 1e6:.0f} MB, shuffle write {s['shuffleWriteBytes'] / 1e6:.0f} MB")

print("Spark UI:", sc.uiWebUrl)
if not args.no_wait:
    input("Explore the Spark UI, then press Enter here to stop Spark... ")
spark.stop()
