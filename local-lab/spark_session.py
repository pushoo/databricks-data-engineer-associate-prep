"""Builds a local SparkSession, with Delta Lake enabled unless you ask otherwise.

With delta=True the first run downloads the Delta jars from Maven Central, so
it needs internet access and takes a minute. Later runs start in seconds.
Scripts that do not touch Delta tables pass delta=False and start right away.
"""

import os

from pyspark.sql import SparkSession

LAB_DIR = os.path.dirname(os.path.abspath(__file__))
WAREHOUSE_DIR = os.path.join(LAB_DIR, "spark-warehouse")


def get_spark(app_name="local-lab", extra_conf=None, delta=True):
    builder = (
        SparkSession.builder.appName(app_name)
        .master("local[*]")
        .config("spark.sql.warehouse.dir", WAREHOUSE_DIR)
        .config("spark.ui.showConsoleProgress", "false")
    )
    for key, value in (extra_conf or {}).items():
        builder = builder.config(key, value)
    if delta:
        from delta import configure_spark_with_delta_pip
        builder = (
            builder
            .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
            .config("spark.sql.catalog.spark_catalog",
                    "org.apache.spark.sql.delta.catalog.DeltaCatalog")
        )
        builder = configure_spark_with_delta_pip(builder)
    spark = builder.getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    return spark
