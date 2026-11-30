# Episode 7: COPY INTO

▶ **Watch on YouTube:** [COPY INTO Explained: Idempotent Loads in Databricks | DE Associate 2027 (Ep 7)](https://youtu.be/-aO9F3OruzM) (premieres Jan 7, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/6eb2460c0703) (publishes Dec 3, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 2. Data Ingestion and Loading (21%) |
| Lab | COPY INTO into an empty table, run twice, force, restore, PATTERN and a SELECT on the source. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |

## What the run showed

- `customers`: 500 rows on the first run, 0 on the second.
- `orders_copy`: 206, then 0. With `force` = true: 412 rows, 200 distinct orders. `RESTORE TABLE ... TO VERSION AS OF 1` brought it back to 206.
- A SELECT on the source cast `order_ts` to TIMESTAMP while loading.

## Exam points

- COPY INTO is idempotent: files already loaded into the table are skipped.
- The target must exist; an empty table with no columns works with `mergeSchema` = true.
- `force` = true disables the skip and loads everything again.
- For a very large number of files, the docs point to Auto Loader; for SQL users they recommend streaming tables.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) for batch 1 first. Episodes 8 and 9 tell you when to run batches 2 and 3.
- The notebooks write to `freshcart.bronze` and `freshcart.silver`, and keep stream state in the volume `freshcart.raw.checkpoints`. Create it once: `CREATE VOLUME IF NOT EXISTS freshcart.raw.checkpoints;`
