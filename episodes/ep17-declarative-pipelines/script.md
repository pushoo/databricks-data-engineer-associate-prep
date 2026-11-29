# Episode 17: Lakeflow Spark Declarative Pipelines: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

In a Lakeflow Spark Declarative Pipeline, which dataset type should read new JSON files from a volume incrementally?

A streaming table? A materialized view? A view? Or a temporary table?

Hold your answer. We are going to build a pipeline from scratch.

This is episode seventeen: Lakeflow Spark Declarative Pipelines. You may know them by the old name, Delta Live Tables.

Declarative means you say what each table should contain. The pipeline works out the order, the dependencies, the retries and the compute.

Create a new ETL pipeline. It opens in the pipeline editor, with a transformations folder and one file.

Rename the pipeline: freshcart pipeline.

Set where its tables go by default. Catalog, freshcart. Schema, pipeline.

The file starts as Python. Switch it to SQL. The same pipeline can mix SQL and Python files.

Now three statements.

Bronze. Create or refresh streaming table, orders bronze.

Select everything, plus the file name from the metadata column, so every row remembers where it came from.

From stream, read files, on the landing folder, format JSON.

Stream read files is Auto Loader. Each run reads only files it has not seen before.

Silver. Create or refresh streaming table, orders silver, with three expectations.

Valid order ID: the order ID is not null. On violation, fail update.

Known coupon: the coupon is null, or one of two real codes. On violation, drop row.

Not cancelled: the status is not cancelled. No action given, so it only warns.

Then cast the IDs, parse the timestamp, and lower the status. From stream of orders bronze.

Reading from stream means silver also only processes new bronze rows.

Gold. Create or refresh materialized view, daily orders.

Count orders by date and status, from orders silver, group by all.

A materialized view stores its result, and recomputes when the pipeline runs.

Run the pipeline.

The first run failed. Those table names still belonged to an earlier test pipeline. A table can belong to only one pipeline at a time.

Drop the old tables, run again, and it works.

The tables tab shows every dataset. Orders bronze, six hundred and eighteen rows. Orders silver, five hundred and seventy nine. Daily orders, recomputed in full.

Expectations on silver: one met, two unmet.

Open it. Five hundred and seventy nine written. Thirty nine dropped, all by known coupon.

Not cancelled failed on one hundred and twenty nine rows. But they were kept, and counted. Valid order ID never failed.

The pipeline graph draws the flow. Source: Auto Loader. Then the bronze streaming table, the silver streaming table, and the materialized view.

You never wrote that order. The pipeline read it from your queries.

The run used serverless compute, in triggered mode: process what is new, then stop. Continuous mode would keep running.

These are normal Unity Catalog tables. Query them from any notebook.

Show tables lists all three. The row counts match the graph. And daily orders has nine rows: three days, three statuses.

Cancelled orders are still there. A warning keeps the row. Data quality gets its own episode, nineteen.

Back to the question. New JSON files, read incrementally.

A streaming table. Answer A.

A materialized view recomputes its result. It does not track which files it has already read.

Two quick questions. Pause after each one.

One. An expectation has no on violation clause. What happens to a failing row?

It is kept, and the failure is recorded in the metrics.

Two. In a pipeline, how does silver read only new rows from bronze?

From stream of the bronze table.

That is a declarative pipeline: streaming tables, a materialized view, and expectations, in one SQL file. The code is in the repo, linked below.

Next episode: view, materialized view, streaming table, or table. Which one sees new data, and when. Subscribe so you do not miss it.
