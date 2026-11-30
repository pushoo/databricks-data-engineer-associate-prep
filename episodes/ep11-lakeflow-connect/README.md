# Episode 11: Lakeflow Connect: standard vs managed connectors

▶ **Watch on YouTube:** [Lakeflow Connect Explained: Standard vs Managed Connectors | DE Associate 2027 (Ep 11)](https://youtu.be/GKOrT9IeBY0) (premieres Jan 11, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/4c73a723ba8b) (publishes Dec 6, 2026)

**Status (28 November 2026):** narration, screen recording and edit are done. Every number on screen comes from a real run in Databricks Free Edition (serverless).

| | |
|---|---|
| Exam section | 2. Data Ingestion and Loading (21%) |
| Lab | The Add data page and the SQL Server managed connector wizard (cancelled, there is no database to reach); upload suppliers.csv with Create or modify table; check it with DESCRIBE DETAIL and SHOW CONNECTIONS. |
| Notebook | [notebook.py](notebook.py) (import into your workspace: Workspace, Import, File) |
| File | [suppliers.csv](suppliers.csv) |
| Script | [script.md](script.md) |
| Captions | [captions.srt](captions.srt) (English, timed to the final cut) |

## What the run showed

- The upload preview read 20 rows and 4 columns into `freshcart.bronze.suppliers`.
- DESCRIBE DETAIL: a managed Delta table, description "Created by the file upload".
- SHOW CONNECTIONS returned no rows: an upload needs no connection.

## Exam points

- Managed connectors (Salesforce, Workday, SQL Server, ServiceNow and more) are configured, not coded.
- A database connector has a gateway that reads the change log, and an ingestion pipeline that lands changes in streaming tables.
- A Unity Catalog connection holds host, port and credentials and is governed like a table.
- Standard connectors (upload, Auto Loader, read_files, COPY INTO) are code you own.

## Before you run it

- Run the generator notebook from [Episode 2](../ep02-free-edition/README.md) and the ingestion notebooks from Episodes 6 to 10 first: these notebooks read `freshcart.bronze` and `freshcart.silver`.
