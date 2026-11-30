# Episode 15: Joins and unions

▶ **Watch on YouTube:** [Joins and Unions in Spark: Broadcast, UNION vs UNION ALL, unionByName | DE Associate 2027 (Ep 15)](https://youtu.be/tBzm3QXJzT4) (premieres Jan 15, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/9b536198647c) (publishes Dec 7, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 3. Data Transformation and Modeling (22%) |
| Lab | Inner, left, multi-key and cross joins; a broadcast join in the plan; UNION vs UNION ALL; union vs unionByName. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- Revenue by category: Pantry first at 7,874.54.
- 245 customers without an order (left join, order_id IS NULL).
- Returns joined on two keys: 3 returns, 2 matching order lines. Cross join: 20 products x 6 cities = 120.
- explain() shows PhotonBroadcastHashJoin. UNION gives 3 rows, UNION ALL gives 6.
- `union` on DataFrames with swapped column order put Calgary in customer_code; `unionByName` fixed it.

## Exam points

- UNION removes duplicates, UNION ALL keeps them and is faster.
- `union` matches columns by position, `unionByName` by name.
- Broadcast the small side with `F.broadcast`; Spark also does it below the threshold (Episode 20).

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
