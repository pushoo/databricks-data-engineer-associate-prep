# Databricks Liquid Clustering and Predictive Optimization: From 32 Files Read to 1

*Episode 31 of a free Databricks Data Engineer Associate 2027 course. Cluster a 20-million-row table by the column you filter on, rewrite it with OPTIMIZE FULL, let CLUSTER BY AUTO pick the keys, and see what predictive optimization runs for you.*

▶ **Video:** [Databricks Liquid Clustering and Predictive Optimization (Ep 31)](https://youtu.be/IbvWMzz02pQ), premieres 31 January 2027 at 9:00 AM ET. Full playlist: [Databricks Certified Data Engineer Associate 2027](https://www.youtube.com/playlist?list=PLNtcTC1lznQA).

```mermaid
flowchart LR
  A["Unclustered table<br/>32 files"] --> B["ALTER TABLE ...<br/>CLUSTER BY (customer_id)"]
  B --> C["OPTIMIZE ... FULL<br/>32 files out, 8 in"]
  C --> D["WHERE customer_id = 4242<br/>1 file read, 88% pruned"]
  style D fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```
*Set the key, rewrite once, and the same query skips almost every file*

## The exam-style question

> A large Delta table is queried mostly by `customer_id`. The filter columns may change later, and you want no full rewrites when they do. What should you use?
>
> A. Partition by `customer_id`<br>B. Z-order by `customer_id` every night<br>C. Liquid clustering<br>D. Bucketing

Hold your answer.

## 1. The baseline: every file is read

The table is `freshcart.gold.orders_history`: 20 million orders in Databricks Free Edition. `DESCRIBE DETAIL` shows **32 files** and about 113 MB.

```sql
DESCRIBE DETAIL freshcart.gold.orders_history;

SELECT count(*) AS orders, round(sum(amount), 2) AS revenue
FROM freshcart.gold.orders_history
WHERE customer_id = 4242;
```

The answer is 176 orders and 17,723.72 of revenue. The query profile tells the real story: **32 files read, 0% pruned**, 94.74 MB read, 1.1 s. Customer 4242's rows are spread over every file, so Spark has to open all of them.

![Query profile before clustering: 32 files read, 0% pruned](images/ep31-before-32-files.jpeg)
*Before: the query reads all 32 files, nothing is pruned*

## 2. Cluster by the filter column

```sql
ALTER TABLE freshcart.gold.orders_history CLUSTER BY (customer_id);
ALTER TABLE freshcart.gold.orders_history SET TBLPROPERTIES ('delta.targetFileSize' = '16mb');
OPTIMIZE freshcart.gold.orders_history FULL;
```

`CLUSTER BY` only sets the key; new writes follow it. Existing data is reclustered by `OPTIMIZE`, and `FULL` rewrites all of it. Here it removed 32 files and added 8 (12.3 s). The small target file size is only so this demo table ends up with several files.

## 3. The same query, after clustering

Run the same query again. Same answer (176 orders), but the query profile now shows **1 file read, 88% pruned**, 9.53 MB read (92% pruned), 817 ms. Rows for one customer now sit together, and file statistics let Delta skip every file that cannot contain `customer_id = 4242`.

![Query profile after clustering: 1 file read, 88% pruned](images/ep31-after-1-file.jpeg)
*After CLUSTER BY and OPTIMIZE: 1 file read, the rest pruned*

## 4. CLUSTER BY AUTO and predictive optimization

```mermaid
flowchart LR
  P["Predictive optimization<br/>(Unity Catalog managed tables)"] --> O["OPTIMIZE<br/>compaction and clustering"]
  P --> V["VACUUM<br/>old files"]
  P --> S["ANALYZE<br/>statistics"]
  P --> K["CLUSTER BY AUTO<br/>chooses the keys"]
```
*What predictive optimization runs for you*

```sql
ALTER TABLE freshcart.gold.orders_history CLUSTER BY AUTO;
SHOW TBLPROPERTIES freshcart.gold.orders_history;

CREATE OR REPLACE TABLE freshcart.gold.daily_revenue CLUSTER BY AUTO AS
SELECT order_date, count(*) AS orders, round(sum(amount), 2) AS revenue
FROM freshcart.gold.orders_history
GROUP BY order_date;
```

With `CLUSTER BY AUTO`, Databricks chooses the clustering keys from how the table is actually queried and changes them as that changes. It works with **predictive optimization**, which runs maintenance for Unity Catalog **managed** tables: `OPTIMIZE`, `VACUUM` and statistics. In Catalog Explorer the table shows Type: MANAGED and predictive optimization inherited from the catalog. `DESCRIBE HISTORY` lists each step as a version.

## 5. Why not partitioning or Z-order?

| | Partitioning | Z-order | Liquid clustering |
|---|---|---|---|
| Good for | low-cardinality columns (dates) | a few filter columns | high or low cardinality |
| Change the columns later | full rewrite | re-run on every OPTIMIZE | change the key, recluster gradually |
| High-cardinality key (customer_id) | thousands of tiny files | works, but costly to keep up | built for it |

Liquid clustering replaces both for new tables, and you cannot combine it with partitioning or Z-order on the same table.

## 6. The answer

**C: liquid clustering.** It skips files on `customer_id`, and you can change the clustering keys later without rewriting the whole table.

Partitioning by `customer_id` (A) creates far too many small partitions, and changing the column means a full rewrite. Z-ordering every night (B) is an expensive rewrite you keep paying for, on fixed columns. Bucketing (D) is not used by Delta tables.

### Exam points

- `CLUSTER BY (col)` sets the key; `OPTIMIZE` clusters data, `OPTIMIZE ... FULL` reclusters everything.
- Check pruning in the query profile: files read and files pruned.
- `CLUSTER BY AUTO` lets Databricks choose the keys.
- Predictive optimization runs `OPTIMIZE`, `VACUUM` and statistics for Unity Catalog managed tables.
- Liquid clustering cannot be combined with partitioning or Z-order.

## 7. Practice

**Q1.** You changed the clustering keys. What reclusters the existing data?<br>
**Q2.** Name two jobs predictive optimization runs for you.

<details><summary>Answers</summary>

Q1, `OPTIMIZE` (with `FULL` to recluster everything). Q2, `OPTIMIZE` and `VACUUM` (it also collects statistics).

</details>

## Next

Next episode: [Debugging failed jobs and pipelines](ep32-debugging-failures.md).

---

*Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions are used; every question is original.*
