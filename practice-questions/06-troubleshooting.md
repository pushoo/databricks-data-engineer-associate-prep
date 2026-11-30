# Section 6: Troubleshooting, Monitoring and Optimization (10%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Script material for video **P6**. Revises Ep 29-32. Original questions; verify against the docs before recording.

## Question 1

In the Spark UI, one stage has 200 tasks. The median task takes 3 seconds and the longest takes 9 minutes, with a shuffle read size about 40 times the median. What is the most likely problem?

- **A.** Too few executors
- **B.** A driver out-of-memory error
- **C.** Too many small files
- **D.** Data skew

<details>
<summary>Answer</summary>

**D.** A few tasks doing far more work than the rest is the signature of skew: some key values hold a disproportionate share of the rows.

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

</details>
