# Episode 10: JSON and nested data

▶ **Watch on YouTube:** [Nested JSON in Databricks: Structs, Arrays, explode, from_json | DE Associate 2027 (Ep 10)](https://youtu.be/sLrB2Cdsvyw) (premieres Jan 10, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/213b9ae7bb28) (publishes Dec 4, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 2. Data Ingestion and Loading (21%) |
| Lab | Structs with a dot, arrays with size and index, explode, JSON strings with a colon, from_json and schema_of_json, and a flat silver table. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |

## What the run showed

- Batch 1: 206 order rows became 618 item rows after explode.
- On the bronze table (strings), `delivery.city` fails with `INVALID_EXTRACT_BASE_FIELD_TYPE`; `delivery:city` works and returns a string.
- `silver.order_items`: 1,880 item rows from 618 orders; top product by revenue: Coffee Beans 340g (3601.83).

## Exam points

- Dot for structs, colon for JSON strings, explode for arrays.
- The colon returns a string; cast with `::`.
- `explode` drops rows whose array is empty or null; `explode_outer` keeps them.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) for batch 1 first. Episodes 8 and 9 tell you when to run batches 2 and 3.
- The notebooks write to `freshcart.bronze` and `freshcart.silver`, and keep stream state in the volume `freshcart.raw.checkpoints`. Create it once: `CREATE VOLUME IF NOT EXISTS freshcart.raw.checkpoints;`
