# Episode 9: Auto Loader schema enforcement and evolution

▶ **Watch on YouTube:** [Auto Loader Schema Evolution and _rescued_data Explained | DE Associate 2027 (Ep 9)](https://youtu.be/WUsmCCd6sl4) (premieres Jan 9, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/338e4987ee02) (publishes Dec 4, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 2. Data Ingestion and Loading (21%) |
| Lab | Batch 3 adds coupon_code; the default stream fails, then the Delta write fails; mergeSchema fixes it; rescue, failOnNewColumns and none side by side. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |

## What the run showed

- Default (addNewColumns): `UnknownFieldException ... can be fixed by an automatic retry: true`, and a new `_schemas/1` was written.
- Restart: `DELTA_METADATA_MISMATCH` on the Delta write. With `mergeSchema` = true on the writer: 618 rows and a `coupon_code` column (511 null, 39 FREESHIP, 36 FRESH5, 32 WELCOME10).
- rescue: 618 rows, 206 with `_rescued_data` such as `{"coupon_code":"FREESHIP","_file_path":".../orders_batch_003.json"}`.
- failOnNewColumns: fails on every restart (`automatic retry: false`). none: 618 rows, no new column, nothing rescued.

## Exam points

- Default mode is addNewColumns when the schema is inferred, none when you provide it.
- The rescued data column catches missing columns, type mismatches and case mismatches.
- Run streams as jobs so they restart after a schema change.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) for batch 1 first. Episodes 8 and 9 tell you when to run batches 2 and 3.
- The notebooks write to `freshcart.bronze` and `freshcart.silver`, and keep stream state in the volume `freshcart.raw.checkpoints`. Create it once: `CREATE VOLUME IF NOT EXISTS freshcart.raw.checkpoints;`
