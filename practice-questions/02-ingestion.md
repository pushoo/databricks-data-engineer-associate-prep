# Section 2: Data Ingestion and Loading (21%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Script material for video **P2**. Revises Ep 6-12. Original questions; verify against the docs before recording.

## Question 1

A `COPY INTO` command loaded 50 files into a table. It is run again an hour later and no new files have arrived. What happens?

- **A.** All 50 files are loaded again and the table has duplicates
- **B.** The command fails because the table is not empty
- **C.** No rows are loaded, because files that were already loaded are skipped
- **D.** The table is overwritten with the same 50 files

<details>
<summary>Answer</summary>

**C.** `COPY INTO` keeps track of the files it has loaded, so rerunning it is safe.

</details>

## Question 2

An Auto Loader stream uses the default schema evolution behaviour. A new column appears in the incoming files. What happens?

- **A.** The new column is ignored permanently
- **B.** The stream stops with an error, the tracked schema is updated, and the column is picked up when the stream restarts
- **C.** The new column's values go to the rescued data column and the stream keeps running
- **D.** The target table is dropped and recreated

<details>
<summary>Answer</summary>

**B.** The default mode adds new columns, but the stream must restart to use the updated schema. Sending new columns to the rescued data column describes rescue mode, not the default.

</details>

## Question 3

Thousands of JSON files land in cloud storage every hour and the schema changes occasionally. Which ingestion method does Databricks recommend for loading them incrementally?

- **A.** Auto Loader
- **B.** The file upload UI
- **C.** A JDBC connection
- **D.** A full reload of the folder on a schedule

<details>
<summary>Answer</summary>

**A.** Auto Loader is designed for large, continuously arriving file sets and supports schema inference and evolution.

</details>

## Question 4

A company wants Salesforce data in Unity Catalog tables, kept up to date incrementally, with as little custom code and maintenance as possible. What should they use?

- **A.** A notebook that calls the Salesforce REST API
- **B.** Auto Loader on manually exported CSV files
- **C.** `COPY INTO` on a weekly export
- **D.** A Lakeflow Connect managed connector

<details>
<summary>Answer</summary>

**D.** Managed connectors are configured, not coded, and Databricks runs the incremental ingestion pipeline for you.

</details>

## Question 5

An `orders` table has an `items` column of type array of structs. Which function produces one row per item?

- **A.** `collect_list`
- **B.** `split`
- **C.** `explode`
- **D.** `concat`

<details>
<summary>Answer</summary>

**C.** `explode` returns a new row for each element of an array. `collect_list` does the opposite, and `split` turns a string into an array.

</details>
