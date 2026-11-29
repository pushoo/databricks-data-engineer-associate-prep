# Episode 12: REST, JDBC, unstructured files and choosing the tool: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

You must ingest data from a REST API. Lakeflow Connect has no connector for it. What is the standard approach?

COPY INTO? Auto Loader? A notebook that calls the API and writes to a Delta table, run as a job? Or a managed connector?

Hold your answer. We are going to call an API from a notebook.

This is episode twelve: REST, JDBC, unstructured files, and choosing the tool.

Start with REST. In Python, requests dot get, on the GitHub API for the Apache Spark repository.

Status two hundred. The response is JSON.

Keep five fields: the name, stars, forks, open issues, and when it was updated. Almost forty five thousand stars, and about twenty nine and a half thousand forks.

Turn it into a DataFrame, add an ingested at timestamp, and append it to a bronze table.

Append means every run adds a row. Run it twice, and you have two rows: a small history of the repository.

Free Edition only allows calls to a short list of trusted sites, which is why this is GitHub.

Next, a database over JDBC. Spark dot read, format JDBC, with the URL, the table, and the user and password.

Free Edition has no database to reach, so this cell is for reading. But know the pattern.

The credentials never sit in the notebook. They come from a secret scope, with dbutils dot secrets dot get.

Then write to bronze, and schedule the notebook as a Lakeflow job.

Now files that are not tables. Images, PDFs, or any file you want to keep as it is.

Use the binary file format. Every file becomes one row: the path, the modification time, the length, and the raw bytes in a content column.

On the products folder: one file, products dot CSV, six hundred and seventy six bytes.

On the orders folder: three files, around sixty six to seventy four thousand bytes each.

Save that as a table, and the raw files live in Delta, next to everything else.

So which tool? Here is the table to remember.

New files keep landing in cloud storage: Auto Loader.

A batch of files you load with SQL, and you want reruns to skip files already loaded: COPY INTO.

A SaaS app or a database, incremental, configured not coded: a managed connector.

A REST API with no connector: a notebook or a job with your own code.

Files that are not rows and columns: binary file.

And to start a load the moment a file arrives, a file arrival trigger. That is coming in episode twenty three.

Back to the question. A REST API, no connector.

A notebook that calls the API and writes to Delta, scheduled as a job. Answer C.

COPY INTO and Auto Loader read files, not APIs.

Two quick questions. Pause after each one.

One. Where should JDBC credentials come from?

A secret scope. Never the notebook.

Two. Which format reads PDFs as one row per file, with the bytes in a content column?

Binary file.

That is ingestion outside the usual paths: REST, JDBC, and binary files. The notebook is in the repo, linked below.

Next episode: from bronze to silver. Cleaning messy data in SQL and PySpark. Subscribe so you do not miss it.
