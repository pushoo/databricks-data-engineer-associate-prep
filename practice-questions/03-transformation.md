# Section 3: Data Transformation and Modeling (22%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Script material for video **P3**. Revises Ep 13-20. Original questions; verify against the docs before recording.

## Question 1

Tables A and B each have 100 rows and no duplicates of their own. Twenty rows are identical in both tables. How many rows do `A UNION B` and `A UNION ALL B` return?

- **A.** 200 and 200
- **B.** 180 and 200
- **C.** 200 and 180
- **D.** 180 and 180

<details>
<summary>Answer</summary>

**B.** `UNION` removes duplicate rows, so the 20 shared rows appear once. `UNION ALL` keeps everything.

</details>

## Question 2

A 500 GB fact table is joined to a 5 MB dimension table. Which approach avoids shuffling the fact table?

- **A.** Broadcast the fact table
- **B.** Use a cross join
- **C.** Increase `spark.sql.shuffle.partitions`
- **D.** Broadcast the dimension table

<details>
<summary>Answer</summary>

**D.** A broadcast join sends a copy of the small table to every executor, so the large table is joined where it already sits.

</details>

## Question 3

A dashboard needs daily revenue totals. The query is expensive, and the team wants the results precomputed and kept up to date without writing refresh logic. Which gold-layer object fits?

- **A.** A materialized view
- **B.** A view
- **C.** A temporary view
- **D.** An external table

<details>
<summary>Answer</summary>

**A.** A materialized view stores its results and is refreshed for you. A regular view reruns the query every time someone reads it.

</details>

## Question 4

A pipeline table declares `CONSTRAINT valid_order EXPECT (order_id IS NOT NULL) ON VIOLATION DROP ROW`. What happens to rows where `order_id` is null?

- **A.** The update fails
- **B.** They are written to the table and flagged
- **C.** They are dropped from the target, the count is recorded in the data quality metrics, and the update continues
- **D.** They are moved to a quarantine table automatically

<details>
<summary>Answer</summary>

**C.** `DROP ROW` removes failing rows and records how many. Without an `ON VIOLATION` clause the rows are kept; `FAIL UPDATE` stops the update.

</details>

## Question 5

Which Spark setting directly controls how many partitions a join or aggregation produces after a shuffle?

- **A.** `spark.executor.memory`
- **B.** `spark.sql.shuffle.partitions`
- **C.** `spark.sql.autoBroadcastJoinThreshold`
- **D.** `spark.driver.memory`

<details>
<summary>Answer</summary>

**B.** `spark.sql.shuffle.partitions` sets the post-shuffle partition count. The broadcast threshold decides whether a join shuffles at all.

</details>
