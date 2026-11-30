# Episode 12: REST, JDBC, unstructured files and choosing the tool

▶ **Watch on YouTube:** [REST API, JDBC and binaryFile in Databricks: Which Ingestion Tool? | DE Associate 2027 (Ep 12)](https://youtu.be/Jtpk-YM7Y2Y) (premieres Jan 12, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/59d9150a354c) (publishes Dec 5, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 2. Data Ingestion and Loading (21%) |
| Lab | Call the GitHub REST API with requests, append it to a bronze table; the JDBC read pattern with a secret scope; binaryFile on the products and orders folders. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- GitHub API: status 200, apache/spark with 44,669 stars and 29,542 forks on 28 November 2026. Two runs appended two rows.
- binaryFile on products: one file, 676 bytes. On orders: three files of 66,898, 66,576 and 73,746 bytes.
- Free Edition only allows outbound calls to trusted domains, which is why the demo uses GitHub.

## Exam points

- No connector for a REST API: a notebook or job with your own code, writing to Delta.
- JDBC credentials come from a secret scope (`dbutils.secrets.get`), never the notebook.
- `binaryFile` gives one row per file: path, modificationTime, length, content.
- Tool choice: Auto Loader for files that keep arriving, COPY INTO for SQL batch loads with idempotent reruns, managed connectors for SaaS and databases, a notebook for APIs, binaryFile for non-tabular files.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
