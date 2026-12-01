# Read the Spark UI Like the Exam Expects: Skew, Shuffle and Spill

*Episode 30 of a free Databricks Data Engineer Associate 2027 course. Spot data skew from Max vs Median, see the shuffle in the plan, find disk spill and fix it, then find the same signals in the serverless query profile.*

▶ **Video:** [Read the Spark UI: Skew, Shuffle and Spill (Ep 30)](https://youtu.be/cX_qKp2LvPY), premieres 30 January 2027 at 9:00 AM ET. Lab scripts: [`03_spark_ui_skew.py`](../local-lab/03_spark_ui_skew.py) and [`05_spark_ui_spill.py`](../local-lab/05_spark_ui_spill.py). Full playlist: [Databricks Certified Data Engineer Associate 2027](https://www.youtube.com/playlist?list=PLNtcTC1lznQA).

```mermaid
flowchart TB
  A1["Summary Metrics:<br/>Max far above Median"] --> B1["DATA SKEW<br/>fix: AQE, broadcast, salting"]
  A2["Spill (Memory) and<br/>Spill (Disk) non-zero"] --> B2["SPILL<br/>fix: more, smaller partitions"]
  A3["Exchange nodes<br/>in the SQL plan"] --> B3["SHUFFLE<br/>fix: broadcast the small side"]
  style B1 fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
  style B2 fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
  style B3 fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```
*Three signals, three places to look*

## The exam-style question

> One stage has 200 tasks. The median task reads 2 MB and takes 1 second. The slowest task reads 400 MB and takes 3 minutes. What is the most likely cause?
>
> A. Disk spill<br>B. Data skew<br>C. Too few executors<br>D. A broadcast join

Hold your answer. We are going to make this exact problem happen and read it in the Spark UI.

This is Section 6: Troubleshooting, Monitoring and Optimization. One catch first: Databricks Free Edition is serverless, and **serverless has no Spark UI**. So the Spark UI part runs in the free local lab on your laptop (open-source Spark, `http://localhost:4040`), and at the end we find the same signals in the serverless **query profile**.

## 1. Make some skew

```bash
python local-lab/03_spark_ui_skew.py
```

It builds 3 million orders where **40% belong to one customer**, joins them to 500 customers and counts orders per customer. Adaptive Query Execution and broadcast joins are switched off on purpose, because both exist to hide this problem. The join uses 16 shuffle partitions.

While the script waits, open `localhost:4040`, go to **Stages** and open the join stage (the one with the most shuffle read).

## 2. Skew: compare Max with Median

![The join stage in the local Spark UI](images/ep30-skew-summary-metrics.jpeg)
*The join stage in the local Spark UI: Max is about ten times the Median for both duration and shuffle read. That is skew*

Scroll to **Summary Metrics**. It shows each metric at Min, 25th percentile, Median, 75th percentile and Max across the stage's tasks. In my run:

- **Duration:** median 0.1 s, max 1.0 s
- **Shuffle Read Size / Records:** median 1.3 MiB / 112,661 records, max 13.5 MiB / 1,332,580 records

When **Max is far above the Median**, a few tasks got far more data than the rest. That is the signature of data skew. Then scroll to the **Tasks** table to find the task:

![The Tasks table](images/ep30-skew-task3.jpeg)
*The Tasks table: task 3 read 1.33 million records (customer 1) while the others read about 110,000*

Task 3 read 1.33 million records, about 40% of all orders: that is customer 1. Every other task finished in well under half a second. On a laptop this is one second against a tenth of a second; on real data it is the 3-minute task in the exam question. The whole stage waits for that one task.

## 3. Shuffle: the Exchange in the plan

```mermaid
flowchart LR
  E1["Executor 1<br/>orders, all customers"] --> SH(("Exchange<br/>shuffle by<br/>customer_id"))
  E2["Executor 2<br/>orders, all customers"] --> SH
  SH --> X3["Executor 3<br/>customer 1: 40% of rows<br/>one big task"]
  SH --> X4["Executor 4<br/>other customers<br/>small tasks"]
  style X3 fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```
*A shuffle moves rows between executors so that matching keys end up together*

Why did one task get all of customer 1? Because of the **shuffle**. To join on `customer_id`, Spark moves every row so that all rows with the same key land in the same partition. Every row for customer 1 lands in one partition, and one partition is processed by one task.

![The join query plan](images/ep30-plan-exchange.jpeg)
*The join query in SQL / DataFrame: an Exchange (shuffle) on each side, then a SortMergeJoin*

Open **SQL / DataFrame** and the join query. In the plan, each **Exchange** node is a shuffle (here `hashpartitioning` on `customer_id` into 16 partitions), and both sides feed a **SortMergeJoin**. In the Stages list, the stage before the exchange shows **Shuffle Write** and the stage after it shows **Shuffle Read**.

Fixes for skew: turn AQE back on (on Databricks it is on by default and splits skewed partitions), broadcast the small table, or spread the hot key with salting.

## 4. Spill: data that did not fit in memory

```bash
python local-lab/05_spark_ui_spill.py
```

This sorts 6 million rows with very little execution memory and only 4 shuffle partitions, so each task holds over 100 MB. Open the sort stage:

![The sort stage with spill](images/ep30-spill.jpeg)
*The sort stage with 4 partitions: 572 MiB spilled from memory and 482 MiB written to disk, spread evenly over all 4 tasks*

Two new rows appear: **Spill (Memory)** 572 MiB and **Spill (Disk)** 482 MiB for the stage, and every one of the 4 tasks spilled. Spill means a task's data did not fit in execution memory, so Spark wrote part of it to disk and read it back. Spill is slow, but it is **evenly spread** here: no single giant task. That is how you tell it apart from skew.

The fix is **more, smaller partitions** (or more memory). Run it again with 64 partitions:

```bash
python local-lab/05_spark_ui_spill.py --partitions 64
```

Same data, each task now holds a small slice, and the spill is gone: 0 MB from memory, 0 MB on disk.

## 5. On serverless: the query profile

![The query profile in Free Edition](images/ep30-query-profile.jpeg)
*The query profile in Free Edition (serverless): the Shuffle operator with its time, peak memory, rows, partitions and bytes spilled to disk*

In Free Edition there is no Spark UI, but the signals are still there. Open **Query History**, pick a query and open its **query profile**. Each operator shows time spent, peak memory, rows and **bytes spilled to disk**, so you can find the slow or spilling step in the same way.

## 6. The answer

**B: data skew.** The median task reads 2 MB and the slowest reads 400 MB: Max far above the Median is skew.

Disk spill (A) shows up as Spill (Memory) and Spill (Disk) rows, not as one giant task. More executors (C) cannot split a single huge partition: one partition is still one task. A broadcast join (D) removes a shuffle; it does not create one giant task.

### Exam points

- Skew: in Summary Metrics, Max far above the Median for Duration and Shuffle Read.
- Shuffle: Exchange nodes in the plan; Shuffle Write before, Shuffle Read after.
- Spill: non-zero Spill (Memory) and Spill (Disk). Fix with more, smaller partitions or more memory.
- Serverless has no Spark UI; use the query profile.

## 7. Practice

**Q1.** In stage metrics, what signals skew?<br>
**Q2.** A stage spills to disk. Name one fix.

<details><summary>Answers</summary>

Q1, Max far above the Median. Q2, more, smaller partitions (or more memory).

</details>

## Next

Next episode: [Liquid Clustering and predictive optimization](ep31-liquid-clustering.md).

---

*Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions are used; every question is original.*
