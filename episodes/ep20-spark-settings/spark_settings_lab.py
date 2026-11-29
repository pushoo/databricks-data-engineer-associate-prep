# Episode 20 local lab: shuffle partitions, AQE and the broadcast threshold, measured on local Spark.
# Run: pip install pyspark, then python spark_settings_lab.py. Timings depend on your machine.
import time
from pyspark.sql import SparkSession, functions as F
spark=(SparkSession.builder.master("local[4]").appName("ep20").config("spark.ui.enabled","false").config("spark.driver.memory","2g").getOrCreate())
spark.sparkContext.setLogLevel("ERROR")
n=3_000_000
orders=spark.range(n).select(F.col("id").alias("order_id"),(F.col("id")%500+1).alias("customer_id"),(F.col("id")%20+101).alias("product_id"),(F.rand(7)*50).alias("amount")).cache(); orders.count()
products=spark.range(101,121).select(F.col("id").alias("product_id"),F.concat(F.lit("cat"),(F.col("id")%5).cast("string")).alias("category"))
def run(label):
    t=time.time(); df=orders.groupBy("customer_id").agg(F.sum("amount").alias("rev")); rows=df.collect(); el=time.time()-t
    print(label,"partitions_after_shuffle",df.rdd.getNumPartitions(),"seconds",round(el,2))
for aqe in ["false","true"]:
    spark.conf.set("spark.sql.adaptive.enabled",aqe)
    for p in ["200","8"]:
        spark.conf.set("spark.sql.shuffle.partitions",p)
        run(f"aqe={aqe} shuffle={p}"); run(f"aqe={aqe} shuffle={p} (2nd)")
spark.conf.set("spark.sql.adaptive.enabled","false")
print("default threshold", spark.conf.get("spark.sql.autoBroadcastJoinThreshold"))
j=orders.join(products,"product_id")
print([l for l in j._jdf.queryExecution().executedPlan().toString().split("\n") if "Join" in l][:1])
spark.conf.set("spark.sql.autoBroadcastJoinThreshold","-1")
j=orders.join(products,"product_id")
print([l for l in j._jdf.queryExecution().executedPlan().toString().split("\n") if "Join" in l][:1])
