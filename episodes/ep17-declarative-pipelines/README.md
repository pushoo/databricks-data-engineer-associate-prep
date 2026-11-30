# Episode 17: Lakeflow Spark Declarative Pipelines

▶ **Watch on YouTube:** [Lakeflow Declarative Pipelines (formerly DLT): Build Bronze to Gold | DE Associate 2027 (Ep 17)](https://youtu.be/PGfyY1eZAtk) (premieres Jan 17, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/846e77751739) (publishes Dec 8, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 3. Data Transformation and Modeling (22%) |
| Lab | Create an ETL pipeline, set the default location to freshcart.pipeline, write bronze and silver streaming tables and a gold materialized view in one SQL file, run it, read the expectation metrics and the graph, then query the tables from a notebook. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| File | [pipeline.sql](pipeline.sql) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- First run failed: the table names were still owned by an earlier test pipeline (a table belongs to one pipeline at a time). After dropping them, the run succeeded.
- orders_bronze 618 rows, orders_silver 579, daily_orders 9 rows (3 days x 3 statuses).
- Expectations: known_coupon (DROP) 39 failed, 6.3%; not_cancelled (warn) 129 failed but kept; valid_order_id (FAIL) 0.

## Exam points

- Read new files incrementally with a streaming table: `FROM STREAM read_files(...)` is Auto Loader.
- `FROM STREAM(orders_bronze)` makes silver incremental too.
- An expectation with no ON VIOLATION clause only warns; DROP ROW removes and counts; FAIL UPDATE stops the update.
- Triggered mode processes what is new and stops; continuous keeps running.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
