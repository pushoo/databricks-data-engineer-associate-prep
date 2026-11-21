"""Delta Lake basics: create, change, history, time travel, restore.

Supports episode 4. Every command here also works in Databricks.

    python local-lab/01_delta_basics.py
"""

from spark_session import get_spark

spark = get_spark("01-delta-basics")
spark.sql("DROP TABLE IF EXISTS products_demo")

# Version 0: create the table.
spark.createDataFrame(
    [(101, "Bananas", 0.59), (104, "Whole Milk 2L", 4.19), (107, "Sourdough Loaf", 4.79)],
    "product_id INT, product_name STRING, unit_price DOUBLE",
).write.format("delta").saveAsTable("products_demo")

# Version 1: a price change. Version 2: a bad delete.
spark.sql("UPDATE products_demo SET unit_price = 0.69 WHERE product_id = 101")
spark.sql("DELETE FROM products_demo WHERE unit_price > 4")

print("\nCurrent table (after the bad delete):")
spark.table("products_demo").show()

print("History: one row per version, written by the transaction log:")
spark.sql("DESCRIBE HISTORY products_demo").select(
    "version", "operation", "operationMetrics"
).show(truncate=60)

print("Time travel: the table as it was at version 1:")
spark.sql("SELECT * FROM products_demo VERSION AS OF 1").show()

# Undo the delete. RESTORE adds a new version; it does not erase history.
spark.sql("RESTORE TABLE products_demo TO VERSION AS OF 1")
print("After RESTORE TABLE ... TO VERSION AS OF 1:")
spark.table("products_demo").show()

versions = spark.sql("DESCRIBE HISTORY products_demo").count()
print(f"The table now has {versions} versions (0 to {versions - 1}).")

spark.stop()
