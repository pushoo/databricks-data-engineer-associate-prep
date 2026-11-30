# Episode 14: Columns, rows and arrays

▶ **Watch on YouTube:** [PySpark Columns, Rows and Arrays: withColumn, filter, explode | DE Associate 2027 (Ep 14)](https://youtu.be/6x6v3uHAWmY) (premieres Jan 14, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/3669569cb165) (publishes Dec 6, 2026)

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
