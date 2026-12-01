# Section 2: Data Ingestion and Loading (21%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Written guides](../articles/README.md)

Script material for video **P2**. Revises Ep 6-12. Original questions. Every answer explains why each wrong option is wrong, with a diagram or a real Databricks screenshot where it helps.

## Question 1

A `COPY INTO` command loaded 50 files into a table. It is run again an hour later and no new files have arrived. What happens?

- **A.** All 50 files are loaded again and the table has duplicates
- **B.** The command fails because the table is not empty
- **C.** No rows are loaded, because files that were already loaded are skipped
- **D.** The table is overwritten with the same 50 files

<details>
<summary>Answer</summary>

**C.** `COPY INTO` keeps track of the files it has loaded, so rerunning it is safe.

Why the others are wrong:

- **A.** That is what a plain `INSERT INTO ... SELECT FROM files` would do. `COPY INTO` remembers loaded files.
- **B.** `COPY INTO` appends to tables that already have data.
- **D.** `COPY INTO` never overwrites; it appends new files only.

```mermaid
flowchart LR
  F["50 files in the folder"] --> C1["COPY INTO, run 1<br/>50 files loaded"]
  C1 --> C2["COPY INTO, run 2<br/>0 files loaded"]
  style C2 fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![The second COPY INTO run in Free Edition: 0 rows affected, because the files were already loaded](images/p2-q1.jpeg)
*The second COPY INTO run in Free Edition: 0 rows affected, because the files were already loaded*

Review: [Ep 7](https://medium.com/p/6eb2460c0703).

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

Why the others are wrong:

- **A.** In the default mode the column is added to the schema, not ignored.
- **C.** That is `rescue` mode, not the default `addNewColumns`.
- **D.** Auto Loader never drops the target table.

```mermaid
flowchart LR
  N["New column in a file"] --> S["Stream stops<br/>UnknownFieldException"]
  S --> U["Schema in _schemas updated"]
  U --> R["Restart: column is loaded"]
  style S fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![The _schemas folder in the checkpoint: version 0 before the new column, version 1 after it](images/p2-q2.jpeg)
*The _schemas folder in the checkpoint: version 0 before the new column, version 1 after it*

Review: [Ep 9](https://medium.com/p/338e4987ee02).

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

Why the others are wrong:

- **B.** The upload UI is for one-off small files, not thousands an hour.
- **C.** JDBC reads from databases, not from files in cloud storage.
- **D.** A full reload rereads everything every time and gets slower as the folder grows.

![The Auto Loader checkpoint: offsets and commits record which files were already processed](images/p2-q3.jpeg)
*The Auto Loader checkpoint: offsets and commits record which files were already processed*

Review: [Ep 8](https://medium.com/p/5a89427fad5c).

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

Why the others are wrong:

- **A.** Works, but it is custom code you have to maintain: paging, retries, schema changes, incremental logic.
- **B.** Manual exports are not incremental and need a person in the loop.
- **C.** A weekly export is neither fresh nor incremental.

![Data Ingestion in Free Edition: file uploads at the top, managed Databricks connectors below](images/p2-q4.jpeg)
*Data Ingestion in Free Edition: file uploads at the top, managed Databricks connectors below*

Review: [Ep 11](https://medium.com/p/4c73a723ba8b).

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

Why the others are wrong:

- **A.** `collect_list` goes the other way: many rows into one array.
- **B.** `split` turns a string into an array; it does not create rows.
- **D.** `concat` joins strings or arrays.

```mermaid
flowchart LR
  O["order 1<br/>items: [a, b, c]"] --> E["explode(items)"]
  E --> R1["order 1, a"]
  E --> R2["order 1, b"]
  E --> R3["order 1, c"]
  style E fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![silver.order_items: one typed row per item after explode](images/p2-q5.jpeg)
*silver.order_items: one typed row per item after explode*

Review: [Ep 10](https://medium.com/p/213b9ae7bb28).

</details>
