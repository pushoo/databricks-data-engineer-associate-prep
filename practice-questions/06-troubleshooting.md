# Section 6: Troubleshooting, Monitoring and Optimization (10%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Written guides](../articles/README.md)

Script material for video **P6**. Revises Ep 29-32. Original questions. Every answer explains why each wrong option is wrong, with a diagram or a real Databricks screenshot where it helps.

## Question 1

In the Spark UI, one stage has 200 tasks. The median task takes 3 seconds and the longest takes 9 minutes, with a shuffle read size about 40 times the median. What is the most likely problem?

- **A.** Too few executors
- **B.** A driver out-of-memory error
- **C.** Too many small files
- **D.** Data skew

<details>
<summary>Answer</summary>

**D.** A few tasks doing far more work than the rest is the signature of skew: some key values hold a disproportionate share of the rows.

Why the others are wrong:

- **A.** More executors cannot split one huge partition.
- **B.** A driver out-of-memory error fails the job; it does not show as one slow task.
- **C.** Small files make many quick tasks, not one huge one.

![The Spark UI summary metrics: Max about ten times the Median is the signature of skew](../articles/images/ep30-skew-summary-metrics.jpeg)
*The Spark UI summary metrics: Max about ten times the Median is the signature of skew*

Review: [Ep 30](../articles/ep30-spark-ui.md).

</details>

## Question 2

A stage's task metrics show a large value for disk spill. What does that mean?

- **A.** The data for those tasks did not fit in memory, so Spark wrote some of it to disk, which slows the stage down
- **B.** The results were saved to a Delta table
- **C.** The cluster ran out of storage and lost data
- **D.** The tasks were cached for reuse

<details>
<summary>Answer</summary>

**A.** Spill happens when a task's data exceeds its available memory. It is slower but not a failure.

Why the others are wrong:

- **B.** Spill is temporary data written during the task, not saved results.
- **C.** Spill does not lose data; the task still finishes.
- **D.** Caching is something you ask for; spill is not.

![A sort stage with spill: every task wrote data to disk because it did not fit in memory](../articles/images/ep30-spill.jpeg)
*A sort stage with spill: every task wrote data to disk because it did not fit in memory*

Review: [Ep 30](../articles/ep30-spark-ui.md).

</details>

## Question 3

A large table is usually filtered by `customer_id` and `order_date`, and the team expects query patterns to change. Which layout approach does Databricks recommend?

- **A.** Partition the table by `customer_id`
- **B.** Increase the shuffle partition count
- **C.** Liquid Clustering with `CLUSTER BY`
- **D.** Partition by date and Z-order by customer

<details>
<summary>Answer</summary>

**C.** Liquid Clustering replaces partitioning and Z-ordering, and the clustering keys can be changed later without rewriting the whole table. Partitioning by a high-cardinality column creates too many small partitions.

Why the others are wrong:

- **A.** A high-cardinality column creates far too many small partitions.
- **B.** Shuffle partitions affect queries, not how the table is laid out.
- **D.** Works today, but changing the columns later means a full rewrite, and Z-order has to be rerun.

```mermaid
flowchart LR
  A["32 files read<br/>0% pruned"] --> C["CLUSTER BY (customer_id)<br/>OPTIMIZE FULL"]
  C --> B["1 file read<br/>88% pruned"]
  style C fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![DESCRIBE TABLE EXTENDED: a managed table with liquid clustering and predictive optimization enabled](images/p6-q3.jpeg)
*DESCRIBE TABLE EXTENDED: a managed table with liquid clustering and predictive optimization enabled*

Review: [Ep 31](../articles/ep31-liquid-clustering.md).

</details>

## Question 4

What does predictive optimization do?

- **A.** Rewrites SQL queries before they run
- **B.** Automatically runs maintenance operations on Unity Catalog managed tables
- **C.** Predicts which jobs will fail
- **D.** Scales clusters before a job starts

<details>
<summary>Answer</summary>

**B.** It identifies tables that would benefit from maintenance, such as compaction and cleanup, and runs it for you.

Why the others are wrong:

- **A.** Query rewriting is the optimizer, not predictive optimization.
- **C.** It does not predict job failures.
- **D.** It does not scale clusters.

```mermaid
flowchart LR
  P["Predictive optimization"] --> O["OPTIMIZE"]
  P --> V["VACUUM"]
  P --> S["Statistics"]
```

![The same table: Predictive Optimization ENABLE, inherited from the metastore](images/p6-q3.jpeg)
*The same table: Predictive Optimization ENABLE, inherited from the metastore*

Review: [Ep 31](../articles/ep31-liquid-clustering.md).

</details>

## Question 5

A notebook fails with a driver out-of-memory error at `df.collect()` on a very large DataFrame. What is the best fix?

- **A.** Add more worker nodes
- **B.** Disable Adaptive Query Execution
- **C.** Increase the shuffle partition count
- **D.** Stop collecting the full result: write it to a table, or aggregate or limit it first

<details>
<summary>Answer</summary>

**D.** `collect()` pulls every row to the driver. More workers do not help, because the driver is the part that runs out of memory.

Why the others are wrong:

- **A.** Workers are executors; the driver still receives every row.
- **B.** AQE changes how executors run the plan, not what `collect()` brings back.
- **C.** Partitions do not change how much data reaches the driver.

```mermaid
flowchart LR
  E1["Executor"] -->|"every row"| Dr["Driver<br/>out of memory"]
  E2["Executor"] -->|"every row"| Dr
  E3["Executor"] -->|"every row"| Dr
  style Dr fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

Review: [Ep 32](../articles/ep32-debugging-failures.md).

</details>
