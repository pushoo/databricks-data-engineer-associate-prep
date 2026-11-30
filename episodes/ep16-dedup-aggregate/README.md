# Episode 16: Deduplication and aggregation

▶ **Watch on YouTube:** [Remove Duplicates in Spark: dropDuplicates vs row_number | DE Associate 2027 (Ep 16)](https://youtu.be/TU8N7LzjE3I) (premieres Jan 16, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/22745635ae73) (publishes Dec 7, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 3. Data Transformation and Modeling (22%) |
| Lab | Count duplicates, compare distinct, dropDuplicates and row_number, then exact vs approximate distinct counts and summary(). |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- Silver orders: 618 rows, 600 distinct order IDs, 18 orders with 2 copies.
- count / distinct / dropDuplicates: 618, 600, 600. orders_clean after row_number: 600.
- Delivered: 358 orders, 174 customers exact vs 166 approximate. Cancelled 69 vs 67. Placed 77 vs 80.
- Order items: average line 14.81, revenue 27,839.05, summary() count 1,880.

## Exam points

- Keep the latest row per key: row_number over a window partitioned by the key, ordered by time descending, keep 1.
- dropDuplicates(subset) keeps one row per key, but not a row you choose.
- approx_count_distinct trades accuracy for speed and memory.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
