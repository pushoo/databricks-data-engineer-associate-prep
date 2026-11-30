# Episode 6: Ingestion patterns: batch, incremental, streaming

▶ **Watch on YouTube:** [Batch vs Incremental vs Streaming Ingestion in Databricks | DE Associate 2027 (Ep 6)](https://youtu.be/OPBWpeYdP6g) (premieres Jan 6, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/396cb3ec529f) (publishes Dec 2, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 2. Data Ingestion and Loading (21%) |
| Lab | Batch load with read_files and CREATE TABLE AS SELECT; why a full reload gets slower every day; incremental and streaming; how to choose. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |

## What the run showed

- A full reload of `orders/` wrote 206 rows on day 1 and 412 rows on day 2 to add 206 new ones (`DESCRIBE HISTORY` rows_written).
- `read_files` adds a `_rescued_data` column when it infers the schema.
- `products` loaded with CTAS: 20 rows.

## Exam points

- Batch reads everything every time; incremental remembers what it loaded; streaming keeps running.
- Incremental does not have to mean always on: `trigger(availableNow=True)` loads what is new, then stops.
- `read_files()` queries files in a volume directly with SQL.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) for batch 1 first. Episodes 8 and 9 tell you when to run batches 2 and 3.
- The notebooks write to `freshcart.bronze` and `freshcart.silver`, and keep stream state in the volume `freshcart.raw.checkpoints`. Create it once: `CREATE VOLUME IF NOT EXISTS freshcart.raw.checkpoints;`
