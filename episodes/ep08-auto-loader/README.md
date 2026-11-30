# Episode 8: Auto Loader basics

▶ **Watch on YouTube:** [Auto Loader Explained: cloudFiles, Checkpoints, File Detection Modes | DE Associate 2027 (Ep 8)](https://youtu.be/ijb-0jpfFEQ) (premieres Jan 8, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/5a89427fad5c) (publishes Dec 3, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 2. Data Ingestion and Loading (21%) |
| Lab | A cloudFiles stream with schemaLocation, checkpointLocation and availableNow; rerun with no new files; land batch 2; compare with COPY INTO; inferColumnTypes; directory listing vs file notification. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |

## What the run showed

- First run: 206 rows. Second run with no new files: still 206.
- The checkpoint folder holds `_schemas/`, `commits/`, `metadata`, `offsets/`, `sources/`.
- After batch 2: 412 rows. COPY INTO on the same folder inserted the same 206 new rows.
- Without `cloudFiles.inferColumnTypes` every JSON column is a string; with it, `order_id` is bigint and `items` is an array of structs.

## Exam points

- The source format is `cloudFiles`.
- `cloudFiles.schemaLocation` stores the inferred schema; the checkpoint makes each file load exactly once.
- On serverless, set the trigger yourself: `availableNow`.
- Databricks recommends Auto Loader in Lakeflow pipelines for production.
- File detection: directory listing is the default (lists the folder each run, no setup). File notification mode uses cloud storage events, scales to large folders, and is recommended with file events (`cloudFiles.useManagedFileEvents`). You can switch modes and keep exactly-once. Added to the video on 28 November.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) for batch 1 first. Episodes 8 and 9 tell you when to run batches 2 and 3.
- The notebooks write to `freshcart.bronze` and `freshcart.silver`, and keep stream state in the volume `freshcart.raw.checkpoints`. Create it once: `CREATE VOLUME IF NOT EXISTS freshcart.raw.checkpoints;`
