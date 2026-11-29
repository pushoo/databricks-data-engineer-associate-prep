# Episode 18: Gold objects: table, view, materialized view, streaming table

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 3. Data Transformation and Modeling (22%) |
| Lab | Build a table, a view, a materialized view and a streaming table on the same sales data, insert one row, compare, refresh, compare again. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- All four started at 1,880 lines and 27,839.05.
- After inserting order 9999 (100.00): only the view showed 1,881 and 27,939.05.
- After REFRESH: the materialized view and streaming table showed 1,881; the table stayed at 1,880.

## Exam points

- View: always fresh, full cost on every read.
- Table: a snapshot until you rewrite it.
- Materialized view: stored result, refreshed on demand or on a schedule, incrementally where possible.
- Streaming table: processes each new row once; does not revisit updated or deleted source rows.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
