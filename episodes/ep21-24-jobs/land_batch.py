# Databricks notebook source
# MAGIC %md
# MAGIC # Land one batch of orders
# MAGIC Task 1 of the `freshcart_daily` job (Ep 21 to 24, 29). Writes one new orders file into the landing volume and reports how many rows it added.
# MAGIC
# MAGIC Parameters: `batch_id`, plus three switches used only for demos: `fail_first_attempt` (Ep 22 retries), `slow_seconds` (Ep 29 slow run), `fail` (Ep 29 failed run).

# COMMAND ----------

dbutils.widgets.text("batch_id", "4")
dbutils.widgets.text("fail_first_attempt", "false")
dbutils.widgets.text("slow_seconds", "0")
dbutils.widgets.text("fail", "false")

batch_id = int(dbutils.widgets.get("batch_id"))
LANDING = "/Volumes/freshcart/raw/landing"
STATE = "/Volumes/freshcart/raw/landing/_job_state"

# COMMAND ----------

import os, time
from freshcart_gen import generate_batch

os.makedirs(STATE, exist_ok=True)
marker = f"{STATE}/attempted_batch_{batch_id:03d}"

if dbutils.widgets.get("fail_first_attempt") == "true" and not os.path.exists(marker):
    open(marker, "w").close()
    raise RuntimeError("Simulated transient error: the source was not ready. A retry will succeed.")

if dbutils.widgets.get("fail") == "true":
    raise ValueError(f"Batch {batch_id}: source file is corrupt")

time.sleep(int(dbutils.widgets.get("slow_seconds")))

# COMMAND ----------

target = f"{LANDING}/orders/orders_batch_{batch_id:03d}.json"
already_there = os.path.exists(target)
generate_batch(LANDING, batch_id=batch_id)
rows = sum(1 for _ in open(target))
new_rows = 0 if already_there else rows
print(f"batch {batch_id}: {rows} rows in {os.path.basename(target)}, new rows: {new_rows}")

# COMMAND ----------

dbutils.jobs.taskValues.set(key="new_rows", value=new_rows)
dbutils.jobs.taskValues.set(key="batch_file", value=os.path.basename(target))
