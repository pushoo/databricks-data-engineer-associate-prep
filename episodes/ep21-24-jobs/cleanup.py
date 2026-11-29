# Databricks notebook source
# MAGIC %md
# MAGIC # Cleanup
# MAGIC Runs with **Run if: All done** (Ep 22), so it runs whether the tasks before it succeeded or failed.

# COMMAND ----------

import os, glob
STATE = "/Volumes/freshcart/raw/landing/_job_state"
removed = [os.remove(p) or os.path.basename(p) for p in glob.glob(f"{STATE}/attempted_batch_*")]
print("removed retry markers:", removed or "none")
