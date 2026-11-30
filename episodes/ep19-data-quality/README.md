# Episode 19: Data quality: expectations and constraints

▶ **Watch on YouTube:** [Data Quality in Databricks: Expectations and CHECK Constraints | DE Associate 2027 (Ep 19)](https://youtu.be/07w7lpc_y7w) (premieres Jan 19, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/5b48f2d240b5) (publishes Dec 9, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 3. Data Transformation and Modeling (22%) |
| Lab | Read the expectation metrics of orders_silver from Episode 17, then add NOT NULL and CHECK constraints to a Delta table and try to break them. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- orders_silver: 579 written, 39 dropped (known_coupon), 129 warned (not_cancelled), 0 for valid_order_id.
- NOT NULL insert failed with DELTA_NOT_NULL_CONSTRAINT_VIOLATED.
- CHECK positive_id was accepted (all 500 rows pass); inserting -5 failed with DELTA_VIOLATE_CONSTRAINT_WITH_VALUES.
- SHOW TBLPROPERTIES lists delta.constraints.positive_id; the table still has 500 rows.

## Exam points

- Expectations act row by row: warn (default), DROP ROW, FAIL UPDATE. Metrics come from the pipeline event log.
- A violated constraint fails the whole write; nothing is committed.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
