# Episode 14: Columns, rows and arrays

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 3. Data Transformation and Modeling (22%) |
| Lab | withColumn, withColumnRenamed, drop, split and filter in PySpark and SQL; collect_set, size and explode. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- 500 silver customers; 72 in Toronto with an email.
- Customer 1 bought all 20 products; exploding customer 2 gives 3 rows.

## Exam points

- `F.split("email", "@").getItem(1)` returns the domain; in SQL `split_part(email, '@', 2)`.
- Combine filter conditions with `&`, each in brackets.
- `collect_set` drops duplicates, `collect_list` keeps them; `explode` turns an array into rows.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
