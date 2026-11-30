# Episode 20: Spark settings: shuffle partitions, broadcast threshold, AQE

▶ **Watch on YouTube:** [Spark Tuning: Shuffle Partitions, Broadcast Threshold, AQE | DE Associate 2027 (Ep 20)](https://youtu.be/zz2_geNFNT8) (premieres Jan 20, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/cf6ee3f151b1) (publishes Dec 9, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless) and, for the tuning measurements, the local Spark lab.

| | |
|---|---|
| Exam section | 3. Data Transformation and Modeling (22%) |
| Lab | On serverless: read and set shuffle partitions, and see executor memory refused. In the local lab: measure shuffle partitions, AQE and the broadcast threshold. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Lab script | [spark_settings_lab.py](spark_settings_lab.py) (run with `python spark_settings_lab.py` where PySpark is installed) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- Serverless: spark.sql.shuffle.partitions reads "auto"; it can be set to 8; spark.executor.memory fails with CONFIG_NOT_AVAILABLE.
- Local lab (Spark 4.2, local[4], 3 million rows), second runs: 200 partitions 1.09 s, 8 partitions 0.22 s; with AQE on, 200 partitions coalesce to 1 at about 0.2 s.
- Default autoBroadcastJoinThreshold 10485760b (10 MB): BroadcastHashJoin. Set to -1: SortMergeJoin.

## Exam points

- Spark broadcasts the small side automatically below the threshold.
- AQE coalesces small partitions, splits skewed ones and can switch join strategy at run time; on by default.
- On serverless the platform manages memory and cluster size.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
