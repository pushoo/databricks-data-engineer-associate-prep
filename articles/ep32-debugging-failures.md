# Debugging Failed Databricks Jobs: Read the Error, Find the Task, Fix the Cause, Repair the Run

*Episode 32 of a free Databricks Data Engineer Associate 2027 course. A four-step recipe for any failed Lakeflow Job, how to tell a transient failure from a persistent one, and the classic compute failures the exam likes, including a driver out of memory after `collect()`.*

▶ **Video:** [Debugging Failed Databricks Jobs (Ep 32)](https://youtu.be/kvgn308jKTE), premieres 1 February 2027 at 9:00 AM ET. Job notebooks: [`episodes/ep21-24-jobs`](../episodes/ep21-24-jobs/README.md). Full playlist: [Databricks Certified Data Engineer Associate 2027](https://www.youtube.com/playlist?list=PLNtcTC1lznQA).

```mermaid
flowchart LR
  A["1. Read the error"] --> B["2. Find the task"]
  B --> C["3. Fix the cause"]
  C --> D["4. Repair the run"]
  style A fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```
*The four-step debugging recipe*

## The exam-style question

> A nightly job fails with an out-of-memory error on the driver, right after a line that calls `collect()` on a large DataFrame. What is the best fix?
>
> A. Add more workers<br>B. Write the result to a table instead of collecting it<br>C. Raise `spark.sql.shuffle.partitions`<br>D. Add a retry to the task

Hold your answer.

This is Section 6: Troubleshooting, Monitoring and Optimization, 10% of the exam. The job is `freshcart_daily` from Episodes 21 to 24 and 29, in Databricks Free Edition.

## 1. Read the error

Open the job, then **Runs**. A failed run is red in the matrix and the list. Open it: the graph shows which task failed and which tasks after it did not run. Click the failed task to see its output and the error at the bottom:

```text
ValueError: Batch 5: source file is corrupt
```

The task page also shows the attempt (here the retry, "1st (latest)"), the job run ID and the task run ID, which you need if you raise a support ticket.

![Failed task page showing the ValueError](images/ep32-read-the-error.jpeg)
*The failed task's page: the error, the attempt and the run IDs*

## 2. Find the task, and the line

The error points to the `land_batch` notebook. Its demo switches make the failure modes easy to reproduce:

```python
if dbutils.widgets.get("fail_first_attempt") == "true" and not os.path.exists(marker):
    open(marker, "w").close()
    raise RuntimeError("Simulated transient error: the source was not ready. A retry will succeed.")

if dbutils.widgets.get("fail") == "true":
    raise ValueError(f"Batch {batch_id}: source file is corrupt")
```

## 3. Transient or persistent?

```mermaid
flowchart LR
  E{"Does the same input<br/>fail every time?"} -->|"no: source busy,<br/>timeout, network"| T["Transient<br/>a retry fixes it"]
  E -->|"yes: bad data, bug,<br/>missing column, OOM"| P["Persistent<br/>fix the cause, then repair"]
```
*Retries only help with transient failures*

A **transient** failure (the source was not ready, a timeout) goes away on its own, so a task retry (Episode 22) fixes it. A **persistent** failure fails the same way every time: retrying only wastes time. A wrong column name is a good example: in the SQL editor, `SELECT order_total FROM freshcart.pipeline.daily_orders` fails with `UNRESOLVED_COLUMN` (SQLSTATE 42703) on every run until you fix the query.

![UNRESOLVED_COLUMN error in the SQL editor](images/ep32-persistent-error.jpeg)
*A persistent error: the same query fails the same way on every run*

## 4. The classic compute failures

- **Driver out of memory:** `collect()` or `toPandas()` pulls every row onto one machine, the driver. Keep the work distributed: write to a table, or aggregate first.
- **Executor out of memory or heavy spill:** partitions are too big. Use more, smaller partitions (Episode 30).
- **One task much slower than the rest:** data skew. Compare Max with Median in the stage metrics (Episode 30).

![Spark UI: collect() job failing on spark.driver.maxResultSize](images/ep32-spark-ui-collect.jpeg)
*Driver memory in the Spark UI: `collect()` fails because the results exceed spark.driver.maxResultSize*

## 5. Repair the run

Fix the cause, then click **Repair run**. The dialog lists only the failed and skipped tasks and lets you change the job parameters for the repair (here `batch_id` 8 and `slow_seconds` 0). Tasks that already succeeded are not run again (Episode 29).

## 6. The answer

**B: write the result to a table instead of collecting it.** `collect()` pulls every row onto the driver, so the fix is to keep the work distributed.

More workers (A) add executor capacity, not driver memory. More shuffle partitions (C) change how executors split the work, not how much `collect()` brings back. A retry (D) only helps transient failures; this one fails the same way every time.

### Exam points

- Recipe: read the error, find the task, fix the cause, repair the run.
- Retries fix transient failures only.
- Driver OOM after `collect()` or `toPandas()`: do not bring large data to the driver.
- Repair run re-runs only failed and skipped tasks, and you can override parameters.

## Next

Next episode: [Managed vs external tables](ep33-managed-vs-external.md).

---

*Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions are used; every question is original.*
