# Section 1: Databricks Intelligence Platform (6%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Written guides](../articles/README.md)

Script material for video **P1**. Revises Ep 3-5. Original questions. Every answer explains why each wrong option is wrong, with a diagram or a real Databricks screenshot where it helps.

## Question 1

A data engineer ran an UPDATE that corrupted a Delta table 20 minutes ago. Which approach returns the table to its earlier state with the least effort?

- **A.** Run `VACUUM` on the table
- **B.** Run `RESTORE TABLE` to the version before the update
- **C.** Drop the table and reload it from the source files
- **D.** Query the table with `VERSION AS OF` and leave it as it is

<details>
<summary>Answer</summary>

**B.** `RESTORE` makes an earlier version current again. `VERSION AS OF` only reads an old version, and `VACUUM` removes old data files, which would make recovery harder.

Why the others are wrong:

- **A.** `VACUUM` deletes old data files. It cannot undo a change, and it removes the files a restore would need.
- **C.** A reload works, but it is slow and loses any changes made after the last load.
- **D.** `VERSION AS OF` only reads the old version. The current table stays corrupted.

```mermaid
flowchart LR
  V2["v2: good data"] --> V3["v3: bad UPDATE"]
  V3 --> R["RESTORE TABLE ... TO VERSION AS OF 2"]
  R --> V4["v4: same data as v2<br/>history kept"]
  style R fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![After RESTORE in Free Edition: the table is back and the restore itself is a new version in the history](images/p1-q1.jpeg)
*After RESTORE in Free Edition: the table is back and the restore itself is a new version in the history*

Review: [Ep 4](https://medium.com/p/79e69e1527d4).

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

Why the others are wrong:

- **A.** Parquet footers describe one file each. They know nothing about which files make up a table version.
- **B.** The disk cache only speeds up reads. It is not durable and has no history.
- **D.** The metastore stores names and permissions. Versions and commits live in the table's own log.

```mermaid
flowchart LR
  W["Each write"] --> L["_delta_log/<br/>00000.json, 00001.json, ..."]
  L --> A["ACID: readers see<br/>whole commits only"]
  L --> T["Time travel:<br/>read any old version"]
  style L fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![Every change is a new commit in _delta_log; DESCRIBE HISTORY lists them](images/p1-q2.jpeg)
*Every change is a new commit in _delta_log; DESCRIBE HISTORY lists them*

Review: [Ep 3](https://medium.com/p/ddd07ff079e7), [Ep 4](https://medium.com/p/79e69e1527d4).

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

Why the others are wrong:

- **B.** The catalog comes first: `retail`.
- **C.** A volume holds files, not tables, and is not part of a table name.
- **D.** The table comes last: `orders`.

```mermaid
flowchart LR
  C["retail<br/>catalog"] --> S["sales<br/>schema"] --> T["orders<br/>table"]
  style S fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![Catalog Explorer: the freshcart catalog and its schemas](images/p1-q3.jpeg)
*Catalog Explorer: the freshcart catalog and its schemas*

Review: [Ep 3](https://medium.com/p/ddd07ff079e7).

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

Why the others are wrong:

- **A.** An all-purpose cluster that stays on bills you all day for a 30-minute job.
- **B.** Cheaper than A, but someone has to remember to start it, and all-purpose compute costs more per unit than jobs compute.
- **C.** Sharing interactive compute makes nightly runs depend on what analysts are doing, and it is billed at the all-purpose rate.

```mermaid
flowchart LR
  S["Schedule 02:00"] --> J["Job cluster created"]
  J --> R["30-minute ETL"]
  R --> T["Cluster terminated<br/>billing stops"]
  style J fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![The notebook compute menu in Free Edition: serverless only. On classic compute, scheduled work runs on job clusters](images/p1-q4.jpeg)
*The notebook compute menu in Free Edition: serverless only. On classic compute, scheduled work runs on job clusters*

Review: [Ep 5](https://medium.com/p/27513f33ffe6).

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

Why the others are wrong:

- **A.** A job cluster runs one scheduled job and then stops. It does not serve ad hoc queries.
- **C.** Sixty clusters to manage and pay for, each mostly idle.
- **D.** One small cluster cannot serve sixty concurrent users.

![The serverless SQL warehouse in Free Edition: starts fast and stops itself after 10 idle minutes](images/p1-q5.jpeg)
*The serverless SQL warehouse in Free Edition: starts fast and stops itself after 10 idle minutes*

Review: [Ep 5](https://medium.com/p/27513f33ffe6).

</details>
