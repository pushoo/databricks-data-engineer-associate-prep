# Section 3: Data Transformation and Modeling (22%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Written guides](../articles/README.md)

Script material for video **P3**. Revises Ep 13-20. Original questions. Every answer explains why each wrong option is wrong, with a diagram or a real Databricks screenshot where it helps.

## Question 1

Tables A and B each have 100 rows and no duplicates of their own. Twenty rows are identical in both tables. How many rows do `A UNION B` and `A UNION ALL B` return?

- **A.** 200 and 200
- **B.** 180 and 200
- **C.** 200 and 180
- **D.** 180 and 180

<details>
<summary>Answer</summary>

**B.** `UNION` removes duplicate rows, so the 20 shared rows appear once. `UNION ALL` keeps everything.

Why the others are wrong:

- **A.** `UNION` removes the 20 duplicates, so it cannot return 200.
- **C.** The two numbers are swapped.
- **D.** `UNION ALL` keeps duplicates, so it returns all 200.

```mermaid
flowchart LR
  A["A: 100 rows"] --> U["UNION: 180<br/>duplicates removed"]
  B["B: 100 rows<br/>(20 shared)"] --> U
  A --> UA["UNION ALL: 200<br/>everything kept"]
  B --> UA
  style U fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![The union trap: UNION ALL matches columns by position, so check the column order too](images/p3-q1.jpeg)
*The union trap: UNION ALL matches columns by position, so check the column order too*

Review: [Ep 15](https://medium.com/p/9b536198647c).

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

Why the others are wrong:

- **A.** Broadcasting 500 GB to every executor would run out of memory.
- **B.** A cross join multiplies the rows; it is never the fix here.
- **C.** More shuffle partitions still shuffle the fact table.

```mermaid
flowchart LR
  D["5 MB dimension"] -->|"copied to every executor"| E1["Executor 1<br/>fact partitions"]
  D --> E2["Executor 2<br/>fact partitions"]
  D --> E3["Executor 3<br/>fact partitions"]
  style D fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![EXPLAIN with a BROADCAST hint in Free Edition: the small table is broadcast and the large one never shuffles](images/p3-q2.jpeg)
*EXPLAIN with a BROADCAST hint in Free Edition: the small table is broadcast and the large one never shuffles*

Review: [Ep 15](https://medium.com/p/9b536198647c), [Ep 20](https://medium.com/p/cf6ee3f151b1).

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

Why the others are wrong:

- **B.** A view reruns the expensive query on every read.
- **C.** A temporary view lasts only for the session.
- **D.** An external table is about where the files live, not about precomputing results.

![After an INSERT and REFRESH: the view and the materialized view both show the new row](images/p3-q3.jpeg)
*After an INSERT and REFRESH: the view and the materialized view both show the new row*

Review: [Ep 18](https://medium.com/p/8fb790f6f066).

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

Why the others are wrong:

- **A.** That is `ON VIOLATION FAIL UPDATE`.
- **B.** That is the default with no `ON VIOLATION` clause: rows are kept and counted.
- **D.** There is no automatic quarantine; you build one yourself with a second table.

```mermaid
flowchart LR
  R["Incoming rows"] --> X{"order_id IS NOT NULL?"}
  X -->|yes| T["Written to the table"]
  X -->|no| Dr["Dropped, counted in<br/>data quality metrics"]
  style Dr fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![The expectations panel: rows written vs dropped, per rule and action](images/p3-q4.jpeg)
*The expectations panel: rows written vs dropped, per rule and action*

Review: [Ep 17](https://medium.com/p/846e77751739), [Ep 19](https://medium.com/p/5b48f2d240b5).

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

Why the others are wrong:

- **A.** Executor memory changes how much each task can hold, not how many partitions there are.
- **C.** The broadcast threshold decides whether a join shuffles at all, not the partition count.
- **D.** Driver memory is for the driver, not for shuffle partitions.

![The Spark settings on serverless: shuffle partitions reads auto and can be set](images/p3-q5.jpeg)
*The Spark settings on serverless: shuffle partitions reads auto and can be set*

Review: [Ep 20](https://medium.com/p/cf6ee3f151b1).

</details>
