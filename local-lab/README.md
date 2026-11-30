# Local lab: open-source Spark and Delta Lake

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Databricks cannot be installed on your own machine. Apache Spark and Delta Lake, the open-source engines underneath it, can. This folder is a second lab for the things Free Edition cannot show, and for practice that does not use your daily Free Edition quota.

## What it is for

| Script | Episode | What you learn |
|---|---|---|
| `01_delta_basics.py` | 4 | Create a Delta table, update, delete, `DESCRIBE HISTORY`, time travel, `RESTORE` |
| `02_freshcart_medallion.py` | 13-16 | Bronze to silver to gold on the FreshCart data: dedup, casts, `explode`, broadcast join, aggregation |
| `03_spark_ui_skew.py` | 30 | A deliberately skewed join, held open so you can read it in the Spark UI |
| `04_spark_settings.py` | 20 | Change shuffle partitions and the broadcast threshold, then measure again |

## What it is not for

These exist only in Databricks, so learn and record them in Free Edition: Auto Loader, COPY INTO, Lakeflow Jobs, Lakeflow Connect, Lakeflow pipelines as Databricks runs them, bundle deployment, predictive optimization, and Unity Catalog grants, row filters, column masks and ABAC policies.

## Setup

1. Install Java 17 or later (`java -version` to check).
2. From the repo root:

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r local-lab/requirements.txt
python project/generate_freshcart.py --out data/raw --batch 1
python project/generate_freshcart.py --out data/raw --batch 2
python project/generate_freshcart.py --out data/raw --batch 3
```

## Run

```bash
python local-lab/01_delta_basics.py
python local-lab/02_freshcart_medallion.py --raw data/raw
python local-lab/03_spark_ui_skew.py        # then open http://localhost:4040
python local-lab/04_spark_settings.py
```

The first Delta run downloads the Delta jars from Maven Central, so it needs internet access and takes about a minute. Scripts 03 and 04 do not use Delta and start right away. If the jar download is blocked on your network, script 02 also runs with `--format parquet`.

## Test status

Checked on 21 November 2026 with Python 3.13, Java 21, PySpark 4.2.0 and delta-spark 4.4.1:

- The data generator and scripts 02 (with `--format parquet`), 03 and 04 ran successfully, and the gold table in 02 was cross-checked against a plain-Python calculation.
- **Script 01 and the Delta mode of script 02 were not run**, because the test machine could not reach Maven Central to download the Delta jars. They use standard Delta Lake SQL, but run them once yourself before recording and fix anything that has changed.

## Reading the Spark UI (script 03)

While the script waits for Enter, open `http://localhost:4040`:

1. **Jobs** tab: find "Skewed join: orders x customers" and open it.
2. **Stages**: open the stage with the largest shuffle read.
3. **Summary Metrics**: compare *Median* with *Max* for Duration and Shuffle Read Size. One task far above the median is data skew. Here it is the task holding customer 1, who owns 40% of the orders.
4. **SQL / DataFrame** tab: the plan shows a `SortMergeJoin`, because broadcasting was switched off.

Then try: set `spark.sql.adaptive.enabled` to `true` in the script and run it again. Watch how Adaptive Query Execution changes the plan.

## Going further (optional)

- **Spark Declarative Pipelines** ships in Apache Spark 4.1 and later as the open-source form of Lakeflow pipelines. Run pipelines with the `spark-pipelines` command; see the guide at spark.apache.org.
- **Unity Catalog open source** (github.com/unitycatalog/unitycatalog) runs a local catalog server with sample catalogs and tables. Good for seeing the three-level namespace, but its permissions model is not the Databricks one the exam tests.
