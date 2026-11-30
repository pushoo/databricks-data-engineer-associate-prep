# Episode 13: Bronze to silver

▶ **Watch on YouTube:** [Bronze to Silver: Cleaning Data in SQL and PySpark | Databricks DE Associate 2027 (Ep 13)](https://youtu.be/gPovDkPwTO4) (premieres Jan 13, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/5d34f753484e) (publishes Dec 5, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 3. Data Transformation and Modeling (22%) |
| Lab | Profile messy bronze customers, clean them into silver with one CREATE TABLE AS SELECT, then clean orders in PySpark. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- Bronze customers: 500 rows, 468 non-null emails, 12 distinct cities.
- Silver customers: 500 rows, 6 distinct cities, 500 signup dates parsed from three formats.
- Silver orders (PySpark): 618 rows for 600 orders; duplicates are handled in Episode 16.

## Exam points

- `nullif(lower(trim(email)), '')` turns empty strings into nulls; `coalesce` does the opposite.
- `coalesce(try_to_date(x, fmt1), try_to_date(x, fmt2), ...)` parses mixed date formats without failing.
- `dropna(subset=["order_id"])` removes rows where only that column is null.
- Overwrite with `overwriteSchema = true` when column types change.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
