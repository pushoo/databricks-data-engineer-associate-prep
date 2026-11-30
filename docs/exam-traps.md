# Exam traps: running revision sheet

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Short facts the exam likes to test, grouped by section. This is a starter list. Add to it after every episode, and check each line against the current docs before you repeat it on camera. Features get renamed and behaviour changes.

## 1. Platform (6%)

- Delta Lake = Parquet data files + a transaction log. The log is what gives ACID transactions, history and time travel.
- Unity Catalog names have three levels: `catalog.schema.table`.
- `SELECT ... VERSION AS OF n` reads an old version. `RESTORE TABLE ... TO VERSION AS OF n` makes it current again.
- Job clusters: scheduled production runs. All-purpose clusters: interactive development. SQL warehouses: many concurrent SQL and BI users.

## 2. Ingestion and Loading (21%)

- COPY INTO and Auto Loader both load each file once. COPY INTO is a SQL command you rerun; Auto Loader is a streaming source (`cloudFiles`) that tracks progress in a checkpoint.
- Auto Loader scales to very large numbers of files and handles schema changes; COPY INTO suits simpler, smaller loads.
- Auto Loader's default schema evolution mode adds new columns, but the stream stops when it first sees one and picks the column up on restart.
- Data that does not fit the schema can be kept in the rescued data column instead of being lost.
- Lakeflow Connect managed connectors are configured, not coded. Standard connectors are the customizable route.
- `explode` turns each element of an array into its own row.

## 3. Transformation and Modeling (22%)

- `UNION` removes duplicates; `UNION ALL` keeps them. PySpark `union` matches columns by position; `unionByName` matches by name.
- A broadcast join copies the small table to every executor, so the large table is not shuffled.
- `dropDuplicates(["key"])` deduplicates on chosen columns; `distinct()` compares whole rows.
- `approx_count_distinct` trades a small error for speed on large data.
- View: query runs every time. Materialized view: results stored and refreshed. Streaming table: each input row processed once, suited to append-style ingestion.
- Pipeline expectations have three behaviours: record and keep the row, drop the row, fail the update.
- `spark.sql.shuffle.partitions` controls partitions after joins and aggregations.

## 4. Lakeflow Jobs (16%)

- Tasks form a DAG; a task runs when the tasks it depends on finish.
- Triggers: scheduled (time), file arrival (new files in storage), table update (a source table changes).
- Data arrives at unpredictable times: use a data-driven trigger, not a schedule.
- Control flow: retries, timeouts, if/else condition, "run if" rules, for-each loops.
- A repair run reruns only the failed tasks and the tasks that depend on them.

## 5. CI/CD (10%)

- Git folders (formerly Repos): branch, commit, push, pull inside the workspace. Pull requests are opened and reviewed in the Git provider.
- Declarative Automation Bundles (formerly Databricks Asset Bundles) are defined in `databricks.yml`.
- Order: `bundle validate`, `bundle deploy`, `bundle run`.
- Targets hold what differs between dev, test and prod; variables and overrides fill in the differences.
- Automated deployments authenticate as a service principal, and secrets never go in the bundle files.

## 6. Troubleshooting, Monitoring and Optimization (10%)

- Skew: within one stage, a few tasks take far longer and read far more than the median task.
- Spill: data did not fit in memory and was written to disk.
- Liquid Clustering (`CLUSTER BY`) replaces partitioning and Z-ordering, and clustering keys can be changed later.
- Predictive optimization runs table maintenance automatically on Unity Catalog managed tables.
- Collecting a large result to the driver is a classic cause of driver out-of-memory errors.
- Compare a slow run with earlier runs in the job's run history before changing anything.

## 7. Governance and Security (15%)

- Drop a managed table: metadata and data go. Drop an external table: only metadata goes; the files stay.
- To query a table you need the table privilege plus `USE CATALOG` and `USE SCHEMA` on its parents.
- Privileges granted on a catalog or schema are inherited by the objects inside it.
- Grant to groups, not individual users. Service principals are identities for automation.
- Column mask: a function decides what each user sees in a column. Row filter: a function decides which rows a user sees.
- ABAC policies apply masks and filters centrally through tags, instead of table by table.
