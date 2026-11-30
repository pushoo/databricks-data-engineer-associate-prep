# Section 1: Databricks Intelligence Platform (6%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Script material for video **P1**. Revises Ep 3-5. Original questions; verify against the docs before recording.

## Question 1

A data engineer ran an UPDATE that corrupted a Delta table 20 minutes ago. Which approach returns the table to its earlier state with the least effort?

- **A.** Run `VACUUM` on the table
- **B.** Run `RESTORE TABLE` to the version before the update
- **C.** Drop the table and reload it from the source files
- **D.** Query the table with `VERSION AS OF` and leave it as it is

<details>
<summary>Answer</summary>

**B.** `RESTORE` makes an earlier version current again. `VERSION AS OF` only reads an old version, and `VACUUM` removes old data files, which would make recovery harder.

</details>

## Question 2

Which part of Delta Lake makes ACID transactions and time travel possible?

- **A.** The footers of the Parquet files
- **B.** The cluster's local disk cache
- **C.** The transaction log, which records every commit to the table
- **D.** The Unity Catalog metastore

<details>
<summary>Answer</summary>

**C.** Every change is recorded as a commit in the table's transaction log. Readers use the log to see a consistent version, and older versions can be read back from it.

</details>

## Question 3

In the query `SELECT * FROM retail.sales.orders`, what is `sales`?

- **A.** A schema
- **B.** A catalog
- **C.** A volume
- **D.** A table

<details>
<summary>Answer</summary>

**A.** Unity Catalog uses a three-level name: catalog, then schema, then table.

</details>

## Question 4

An ETL notebook runs unattended every night and takes 30 minutes. The team uses classic compute and wants the lowest cost. Which compute should run it?

- **A.** An all-purpose cluster that stays on all day
- **B.** An all-purpose cluster that an engineer starts by hand each night
- **C.** The cluster the analysts use for interactive work
- **D.** A job cluster that is created for the run and terminated when it ends

<details>
<summary>Answer</summary>

**D.** Job clusters exist only for the duration of the run, which is the cheapest fit for scheduled production work. All-purpose clusters are for interactive development.

</details>

## Question 5

Sixty analysts run ad hoc SQL queries and dashboards at unpredictable times. They need fast start-up and nobody wants to manage clusters. Which compute fits best?

- **A.** A job cluster
- **B.** A serverless SQL warehouse
- **C.** One all-purpose cluster per analyst
- **D.** A single-node all-purpose cluster

<details>
<summary>Answer</summary>

**B.** SQL warehouses are built for many concurrent SQL and BI users, and the serverless type starts quickly with no infrastructure to manage.

</details>
