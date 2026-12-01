# Databricks Data Engineer Associate Practice Test 1: 45 Questions with Answers

▶ **Video:** [Practice Test 1: 45 Questions with Answers](https://youtu.be/T1d_4Byo-0Y), premieres 6 February 2027 at 9:00 AM ET. Full playlist: [Databricks Certified Data Engineer Associate 2027](https://www.youtube.com/playlist?list=PLNtcTC1lznQA).

45 original multiple-choice questions, weighted across all 7 sections of the exam like the real test. Every answer explains why the right option is right and why each wrong one is wrong, and names the episode to rewatch.

```mermaid
pie showData title Questions per exam section (45)
  "S1 Databricks Intelligence Platform" : 4
  "S2 Data Ingestion and Loading" : 9
  "S3 Data Transformation and Modeling" : 9
  "S4 Working with Lakeflow Jobs" : 7
  "S5 Implementing CI/CD" : 5
  "S6 Troubleshooting, Monitoring and Optimization" : 4
  "S7 Governance and Security" : 7
```

## How to take it

1. Grab a pen and write 1 to 45 down the page.
2. Write A, B, C or D for each question before you open its answer. In the video each question gets 20 seconds; pause if you need more. The real exam gives you 90 minutes.
3. Do not look anything up. The point is to find your gaps.
4. Check yourself with the answers under each question, or the answer key at the end.

## Your score

| Score | What it means | What to do |
|---|---|---|
| 36 to 45 (80% or more) | Exam ready | Book the exam, and take Practice Test 2 in a few days to confirm |
| Below 36 | Not yet | Rewatch the episodes named in the answers you missed, starting with Ingestion and Transformation, then retake |

## Questions 1 to 15

### Question 1

When no new rows arrive, a job should skip its transform and refresh tasks. Which task type makes that decision inside the job?

- **A.** A for each task
- **B.** An if/else condition task
- **C.** A retry policy
- **D.** A task timeout

<details>
<summary>Answer</summary>

**B. An if/else condition task**

It compares a value, such as a task value, and runs the true or false branch.

Why the others are wrong:

- **A.** It repeats a task over a list of inputs
- **C.** It reruns a failed task, it does not branch
- **D.** It stops a task that runs too long

*Section 4: Working with Lakeflow Jobs. Review: [Ep 22](https://medium.com/p/137d1a5d75d7).*

</details>


### Question 2

A job has a job parameter batch_id = 5. One notebook task also has its own task parameter batch_id = 4. What value does the notebook receive at run time?

- **A.** 4
- **B.** Both, as a list
- **C.** 5
- **D.** The run fails because of the name clash

<details>
<summary>Answer</summary>

**C. 5**

Job parameters are pushed down to tasks and override a task parameter with the same name.

Why the others are wrong:

- **A.** The task's own setting loses to the job parameter
- **B.** A parameter has one value
- **D.** The UI only warns that the job parameter overrides it

*Section 4: Working with Lakeflow Jobs. Review: [Ep 24](https://medium.com/p/d05b6420dba4).*

</details>


### Question 3

A partner company does not use Databricks but needs read access to one live table. What should you use?

- **A.** Lakehouse Federation
- **B.** Export a CSV and email it
- **C.** OpenSharing, formerly Delta Sharing, with open sharing to an external recipient
- **D.** GRANT SELECT to the partner's email address

<details>
<summary>Answer</summary>

**C. OpenSharing, formerly Delta Sharing, with open sharing to an external recipient**

Open sharing gives any platform read access to live data without copying it.

Why the others are wrong:

- **A.** It reads external databases into Databricks, the other direction
- **B.** It is a copy that goes stale and is not governed
- **D.** They are not a user in your account

*Section 7: Governance and Security. Review: [Ep 33](ep33-managed-vs-external.md) to 36.*

</details>


### Question 4

A cleanup task must run after its upstream tasks finish, whether they succeeded or failed. Which Run if setting should it use?

- **A.** All done
- **B.** All succeeded
- **C.** None failed
- **D.** At least one failed

<details>
<summary>Answer</summary>

**A. All done**

All done waits for every upstream task to finish, whatever the result.

Why the others are wrong:

- **B.** That is the default, and it skips cleanup when something fails
- **C.** It skips cleanup whenever anything fails
- **D.** It would skip cleanup on a good day

*Section 4: Working with Lakeflow Jobs. Review: [Ep 22](https://medium.com/p/137d1a5d75d7).*

</details>


### Question 5

A bundle target uses mode: development. What happens when you deploy it?

- **A.** Resources get a [dev your-name] prefix, and schedules and triggers are paused
- **B.** It deletes the other targets
- **C.** It deploys straight to production
- **D.** Nothing is deployed; it only validates

<details>
<summary>Answer</summary>

**A. Resources get a [dev your-name] prefix, and schedules and triggers are paused**

Development mode keeps each person's copy separate and stops it from running on a schedule.

Why the others are wrong:

- **B.** Targets are independent
- **C.** Production uses mode: production
- **D.** That is bundle validate

*Section 5: Implementing CI/CD. Review: [Ep 27](https://medium.com/p/767cef120b88).*

</details>


### Question 6

A silver table has several rows per order_id, each with an updated_at time. The team needs only the latest row per order, with all its columns. Which approach is correct?

- **A.** GROUP BY order_id with max(updated_at)
- **B.** SELECT DISTINCT *
- **C.** Keep rows where row_number() over (PARTITION BY order_id ORDER BY updated_at DESC) = 1
- **D.** dropDuplicates(["order_id"])

<details>
<summary>Answer</summary>

**C. Keep rows where row_number() over (PARTITION BY order_id ORDER BY updated_at DESC) = 1**

The window numbers each order's rows from newest to oldest, so row one is the latest, with every column.

Why the others are wrong:

- **A.** You get the latest time, but lose the other columns
- **B.** The rows differ in updated_at, so DISTINCT keeps all of them
- **D.** It keeps one row per order, but not necessarily the latest

*Section 3: Data Transformation and Modeling. Review: [Ep 16](https://medium.com/p/22745635ae73).*

</details>


### Question 7

In an Auto Loader stream, what is the cloudFiles.schemaLocation option for?

- **A.** It is where bad records are moved
- **B.** It replaces the checkpoint location
- **C.** It is where the target table's data files are written
- **D.** It stores the inferred schema so later runs reuse and evolve it

<details>
<summary>Answer</summary>

**D. It stores the inferred schema so later runs reuse and evolve it**

Auto Loader saves the schema there and updates it when new columns appear.

Why the others are wrong:

- **A.** Values that do not fit the schema go to the rescued data column
- **B.** The checkpoint location, which tracks progress, is a separate setting
- **C.** The target table decides that

*Section 2: Data Ingestion and Loading. Review: [Ep 9](https://medium.com/p/338e4987ee02).*

</details>


### Question 8

A task sometimes hangs for hours. The job should stop it after 30 minutes and try once more. What should be configured on the task?

- **A.** A duration threshold notification
- **B.** A 30 minute timeout and one retry
- **C.** Run if set to All done
- **D.** A continuous trigger

<details>
<summary>Answer</summary>

**B. A 30 minute timeout and one retry**

The timeout fails the stuck attempt, and the retry starts it again; the timeout applies to each attempt.

Why the others are wrong:

- **A.** It alerts you, but does not stop or rerun the task
- **C.** It controls when a task starts, not how long it runs
- **D.** It is about starting runs, not stopping a stuck task

*Section 4: Working with Lakeflow Jobs. Review: [Ep 22](https://medium.com/p/137d1a5d75d7).*

</details>


### Question 9

Incoming JSON files sometimes contain price as the text "N/A" where the schema expects a double. The team wants to keep the row and not lose the bad value. What should they rely on?

- **A.** The rescued data column
- **B.** Setting schemaEvolutionMode to none
- **C.** COPY INTO with force set to true
- **D.** Predictive optimization

<details>
<summary>Answer</summary>

**A. The rescued data column**

Auto Loader keeps values that do not match the schema in underscore rescued data, so the row stays and nothing is lost.

Why the others are wrong:

- **B.** That ignores new columns; it does nothing to save a mistyped value
- **C.** force reloads files that were already loaded, it does not handle bad values
- **D.** It runs table maintenance, not ingestion

*Section 2: Data Ingestion and Loading. Review: [Ep 9](https://medium.com/p/338e4987ee02).*

</details>


### Question 10

A team wants to keep raw CSV files and images under Unity Catalog governance and read them with paths like /Volumes/freshcart/raw/landing/. Which object should they create?

- **A.** A managed table
- **B.** An external location
- **C.** A volume
- **D.** A materialized view

<details>
<summary>Answer</summary>

**C. A volume**

A volume governs non-tabular files and gives them a slash Volumes path.

Why the others are wrong:

- **A.** A table holds rows and columns, not images or raw files
- **B.** An external location registers a cloud storage path and its credential, users read files through a volume or table, not directly through it
- **D.** It stores query results, not files

*Section 1: Databricks Intelligence Platform. Review: [Ep 3](https://medium.com/p/ddd07ff079e7).*

</details>


### Question 11

The security team must find out who read a sensitive table last week. Where should they look?

- **A.** DESCRIBE HISTORY on the table
- **B.** The Spark UI
- **C.** The audit log system table, system.access.audit
- **D.** Data lineage

<details>
<summary>Answer</summary>

**C. The audit log system table, system.access.audit**

Audit logs record who did what, including reads, and the system table makes them queryable.

Why the others are wrong:

- **A.** It records writes, not reads
- **B.** It shows job execution details, not who accessed data
- **D.** Lineage shows which objects connect, not each person's access

*Section 7: Governance and Security. Review: [Ep 33](ep33-managed-vs-external.md) to 36.*

</details>


### Question 12

A CDC feed of customer changes can arrive out of order. The target must keep the full history of every address change. What should the pipeline use?

- **A.** MERGE INTO with WHEN MATCHED UPDATE
- **B.** A materialized view with SELECT DISTINCT
- **C.** AUTO CDC INTO ... STORED AS SCD TYPE 2
- **D.** INSERT OVERWRITE

<details>
<summary>Answer</summary>

**C. AUTO CDC INTO ... STORED AS SCD TYPE 2**

Auto C D C orders changes by the sequence column and keeps every version with start and end times.

Why the others are wrong:

- **A.** It overwrites the old address, and out-of-order events can leave the wrong value
- **B.** It does not apply changes in order or track history
- **D.** It replaces the table and keeps no history

*Section 3: Data Transformation and Modeling. Review: [Ep 17](https://medium.com/p/846e77751739).*

</details>


### Question 13

Task land_batch counts new rows. A later if/else task must branch on that number. How should land_batch pass it on?

- **A.** Create a temporary view
- **B.** Change the job parameter from inside the notebook
- **C.** dbutils.jobs.taskValues.set("new_rows", n), read as {{tasks.land_batch.values.new_rows}}
- **D.** Print it and read the driver log

<details>
<summary>Answer</summary>

**C. dbutils.jobs.taskValues.set("new_rows", n), read as {{tasks.land_batch.values.new_rows}}**

Task values are built for passing small results between tasks in the same run.

Why the others are wrong:

- **A.** A temporary view only lives in that task's session
- **B.** Job parameters are fixed when the run starts, a task cannot change them
- **D.** Other tasks cannot read another task's output that way

*Section 4: Working with Lakeflow Jobs. Review: [Ep 24](https://medium.com/p/d05b6420dba4).*

</details>


### Question 14

A GitHub Actions workflow should check every pull request's bundle for errors, without changing anything in the workspace. Which command should it run?

- **A.** databricks bundle deploy
- **B.** databricks bundle validate
- **C.** databricks bundle destroy
- **D.** databricks bundle run

<details>
<summary>Answer</summary>

**B. databricks bundle validate**

Validate checks the configuration and deploys nothing.

Why the others are wrong:

- **A.** Deploy changes the workspace
- **C.** It deletes deployed resources
- **D.** Run starts a job or pipeline

*Section 5: Implementing CI/CD. Review: [Ep 28](https://medium.com/p/0868d45c3917).*

</details>


### Question 15

The column items is an array of structs with quantity and price. The team wants a new array of quantity times price for each order, keeping one row per order. Which function fits?

- **A.** array_contains(items, 0)
- **B.** filter(items, x -> x.quantity > 0)
- **C.** explode(items)
- **D.** transform(items, x -> x.quantity * x.price)

<details>
<summary>Answer</summary>

**D. transform(items, x -> x.quantity * x.price)**

transform applies the expression to every element and returns an array, one row per order.

Why the others are wrong:

- **A.** It returns true or false, not an array of totals
- **B.** filter keeps some elements, it does not compute new values
- **C.** explode makes one row per item, so you lose one row per order

*Section 3: Data Transformation and Modeling. Review: [Ep 14](https://medium.com/p/3669569cb165).*

</details>


## Questions 16 to 30

### Question 16

A pipeline must stop and fail if any row has a negative amount, so no bad data reaches the target. Which expectation does that?

- **A.** EXPECT (amount >= 0)
- **B.** A WHERE amount >= 0 filter in a gold view
- **C.** EXPECT (amount >= 0) ON VIOLATION DROP ROW
- **D.** EXPECT (amount >= 0) ON VIOLATION FAIL UPDATE

<details>
<summary>Answer</summary>

**D. EXPECT (amount >= 0) ON VIOLATION FAIL UPDATE**

Fail update stops the update as soon as a row breaks the rule.

Why the others are wrong:

- **A.** With no action, bad rows are kept and only counted in the metrics
- **B.** The bad rows still land in the target, and nothing fails
- **C.** It drops bad rows, but the pipeline keeps going

*Section 3: Data Transformation and Modeling. Review: [Ep 19](https://medium.com/p/5b48f2d240b5).*

</details>


### Question 17

Auto Loader runs with cloudFiles.inferColumnTypes set to true. It infers zip_code as an integer, so leading zeros are lost. What is the cleanest fix?

- **A.** Switch schemaEvolutionMode to rescue
- **B.** Set cloudFiles.maxFilesPerTrigger to 1
- **C.** Add cloudFiles.schemaHints with 'zip_code STRING'
- **D.** Turn on mergeSchema on the target table

<details>
<summary>Answer</summary>

**C. Add cloudFiles.schemaHints with 'zip_code STRING'**

A schema hint overrides inference for that one column and keeps the rest automatic.

Why the others are wrong:

- **A.** Rescue is about new columns; zip_code would still be inferred as an integer
- **B.** It limits batch size; it does not change types
- **D.** It allows new columns; it does not change an inferred type

*Section 2: Data Ingestion and Loading. Review: [Ep 9](https://medium.com/p/338e4987ee02).*

</details>


### Question 18

Analysts sometimes need to join a PostgreSQL table with lakehouse tables. The data should stay in PostgreSQL, be governed by Unity Catalog, and not be copied. What should the team set up?

- **A.** Lakehouse Federation with a foreign catalog
- **B.** Auto Loader
- **C.** OpenSharing, formerly Delta Sharing
- **D.** COPY INTO

<details>
<summary>Answer</summary>

**A. Lakehouse Federation with a foreign catalog**

It queries the external database in place, with Unity Catalog permissions on top.

Why the others are wrong:

- **B.** It loads files from cloud storage, which copies data
- **C.** It shares lakehouse data out to other organizations; it does not read PostgreSQL
- **D.** It also copies files into a table

*Section 2: Data Ingestion and Loading. Review: [Ep 6](https://medium.com/p/396cb3ec529f) and 12.*

</details>


### Question 19

Each day a file of customer changes arrives. Existing customers must be updated and new customers inserted, matched on customer_id. Which statement does this in one step?

- **A.** MERGE INTO with WHEN MATCHED UPDATE and WHEN NOT MATCHED INSERT
- **B.** CREATE OR REPLACE TABLE
- **C.** INSERT INTO
- **D.** INSERT OVERWRITE

<details>
<summary>Answer</summary>

**A. MERGE INTO with WHEN MATCHED UPDATE and WHEN NOT MATCHED INSERT**

Merge is an upsert; it updates matches and inserts the rest in one transaction.

Why the others are wrong:

- **B.** It rebuilds the table from the query and loses everything else
- **C.** It only appends, so existing customers get duplicates
- **D.** It replaces the whole table with just today's file

*Section 3: Data Transformation and Modeling. Review: [Ep 16](https://medium.com/p/22745635ae73).*

</details>


### Question 20

Sales reps must only see rows for their own region, and managers must see every row. The rule should apply to every query on the table. What fits?

- **A.** A column mask
- **B.** A row filter function applied with ALTER TABLE ... SET ROW FILTER
- **C.** GRANT SELECT with a WHERE clause
- **D.** A separate copy of the table per region

<details>
<summary>Answer</summary>

**B. A row filter function applied with ALTER TABLE ... SET ROW FILTER**

The function returns true or false per row, for example using group membership.

Why the others are wrong:

- **A.** A mask changes what a column shows; it does not remove rows
- **C.** Grants cannot have a WHERE clause
- **D.** Copies drift and multiply the work

*Section 7: Governance and Security. Review: [Ep 35](ep35-row-filters-column-masks.md).*

</details>


### Question 21

The column payload is a JSON string like {"customer": {"id": 42}}. Which SQL expression returns the customer id?

- **A.** explode(payload)
- **B.** payload['customer']['id']
- **C.** payload.customer.id
- **D.** payload:customer.id

<details>
<summary>Answer</summary>

**D. payload:customer.id**

The colon syntax reads fields straight out of a JSON string.

Why the others are wrong:

- **A.** explode turns an array or map into rows; payload is a string
- **B.** Bracket lookups work on maps and arrays, not on a string
- **C.** Dot notation works on a struct, but payload is a string

*Section 2: Data Ingestion and Loading. Review: [Ep 10](https://medium.com/p/213b9ae7bb28).*

</details>


### Question 22

A managed table was dropped by mistake three days ago. How can it be recovered?

- **A.** UNDROP TABLE
- **B.** RESTORE TABLE ... TO VERSION AS OF
- **C.** Time travel with VERSION AS OF
- **D.** It cannot be recovered

<details>
<summary>Answer</summary>

**A. UNDROP TABLE**

Unity Catalog keeps dropped tables for a recovery period, seven days by default.

Why the others are wrong:

- **B.** Restore works on a table that exists; this one was dropped
- **C.** You cannot query a table that no longer exists
- **D.** It can, within the recovery period

*Section 7: Governance and Security. Review: [Ep 33](ep33-managed-vs-external.md).*

</details>


### Question 23

An engineer runs CREATE TABLE gold.top_customers AS SELECT ... from silver. The next day, new orders land in silver. What does gold.top_customers show?

- **A.** Only the new orders
- **B.** An error, because the source changed
- **C.** The new results, refreshed automatically
- **D.** The old results, until the statement is run again

<details>
<summary>Answer</summary>

**D. The old results, until the statement is run again**

Create table as select is a one-time snapshot; nothing refreshes it.

Why the others are wrong:

- **A.** It never reads silver again
- **B.** The table is independent of its source after creation
- **C.** That is what a materialized view or a view gives you, not a table created as select

*Section 3: Data Transformation and Modeling. Review: [Ep 18](https://medium.com/p/8fb790f6f066).*

</details>


### Question 24

A query on a serverless SQL warehouse is slow. Where do you see each operator with its time and row counts?

- **A.** The query profile
- **B.** The cluster event log
- **C.** DESCRIBE HISTORY
- **D.** The Spark UI

<details>
<summary>Answer</summary>

**A. The query profile**

It shows the plan as a graph, with time, rows and memory per operator.

Why the others are wrong:

- **B.** It records cluster events, such as resizing, not query operators
- **C.** It lists table versions, not query performance
- **D.** Serverless compute does not give you the Spark UI; the query profile replaces it

*Section 6: Troubleshooting, Monitoring and Optimization. Review: [Ep 30](ep30-spark-ui.md).*

</details>


### Question 25

Analysts have SELECT on schema gold. One table, gold.salaries, must be hidden from them. What works in Unity Catalog?

- **A.** Add a comment that says confidential
- **B.** REVOKE SELECT ON TABLE gold.salaries
- **C.** DENY SELECT ON TABLE gold.salaries
- **D.** Grant SELECT on the tables they need instead of the whole schema, or move salaries to a restricted schema

<details>
<summary>Answer</summary>

**D. Grant SELECT on the tables they need instead of the whole schema, or move salaries to a restricted schema**

Unity Catalog has no deny, so you narrow what you grant.

Why the others are wrong:

- **A.** Comments do not control access
- **B.** The privilege comes from the schema grant, so revoking at table level removes nothing
- **C.** Unity Catalog has no DENY statement

*Section 7: Governance and Security. Review: [Ep 34](ep34-grant-revoke-deny.md).*

</details>


### Question 26

After deploying, an engineer wants to start the job with resource key freshcart_daily in the dev target from the command line. Which command does it?

- **A.** databricks bundle validate -t dev
- **B.** databricks bundle deploy --run
- **C.** databricks bundle run -t dev freshcart_daily
- **D.** databricks bundle summary

<details>
<summary>Answer</summary>

**C. databricks bundle run -t dev freshcart_daily**

Bundle run starts a deployed resource by its key in the chosen target.

Why the others are wrong:

- **A.** Validate only checks the configuration
- **B.** Deploy has no option to run a job
- **D.** Summary lists what is deployed; it starts nothing

*Section 5: Implementing CI/CD. Review: [Ep 26](https://medium.com/p/cbec4992cb0f).*

</details>


### Question 27

A streaming job appends thousands of tiny files to a Delta table every day, and reads keep getting slower. Which command compacts them?

- **A.** ANALYZE TABLE
- **B.** OPTIMIZE
- **C.** VACUUM
- **D.** REFRESH TABLE

<details>
<summary>Answer</summary>

**B. OPTIMIZE**

Optimize rewrites many small files into fewer large ones.

Why the others are wrong:

- **A.** It collects statistics
- **C.** Vacuum removes files the table no longer uses; it does not merge active ones
- **D.** It clears cached metadata

*Section 6: Troubleshooting, Monitoring and Optimization. Review: [Ep 31](ep31-liquid-clustering.md).*

</details>


### Question 28

A data engineer has a 30 MB CSV file on their laptop and needs it as a Delta table once, for a quick analysis. What is the simplest way?

- **A.** Upload it with the create or modify table page in the UI
- **B.** Use a Lakeflow Connect Salesforce connector
- **C.** Add a file arrival trigger to a job
- **D.** Set up an Auto Loader stream

<details>
<summary>Answer</summary>

**A. Upload it with the create or modify table page in the UI**

The upload page turns a small local file into a table in a few clicks.

Why the others are wrong:

- **B.** That connector reads Salesforce, not a local file
- **C.** It watches cloud storage for new files; it cannot see a laptop
- **D.** Auto Loader is built for ongoing loads from cloud storage, not a one-off file on a laptop

*Section 2: Data Ingestion and Loading. Review: [Ep 6](https://medium.com/p/396cb3ec529f).*

</details>


### Question 29

An Auto Loader stream on serverless compute should run once a day, load every file that arrived since the last run, and then stop. Which trigger should it use?

- **A.** trigger(availableNow=True)
- **B.** trigger(continuous='1 second')
- **C.** trigger(processingTime='24 hours')
- **D.** No trigger at all

<details>
<summary>Answer</summary>

**A. trigger(availableNow=True)**

It processes everything new in batches, then stops, and it works on serverless.

Why the others are wrong:

- **B.** Continuous mode never stops
- **C.** The stream would stay running between batches, and serverless does not support time-based triggers
- **D.** The default runs micro-batches forever

*Section 2: Data Ingestion and Loading. Review: [Ep 8](https://medium.com/p/5a89427fad5c).*

</details>


### Question 30

Someone deleted rows from a Delta table two hours ago. An analyst needs to read the table as it was before the delete, without changing the current table. What should they use?

- **A.** RESTORE TABLE ... TO TIMESTAMP AS OF
- **B.** VACUUM
- **C.** SELECT ... TIMESTAMP AS OF (time travel)
- **D.** DESCRIBE DETAIL

<details>
<summary>Answer</summary>

**C. SELECT ... TIMESTAMP AS OF (time travel)**

Time travel reads an older version from the transaction log and leaves the current table alone.

Why the others are wrong:

- **A.** Restore changes the current table, and the question says not to
- **B.** Vacuum deletes old files, which can make time travel impossible
- **D.** It shows table metadata such as size and location, not old data

*Section 1: Databricks Intelligence Platform. Review: [Ep 4](https://medium.com/p/79e69e1527d4).*

</details>


## Questions 31 to 45

### Question 31

A report must list every order, including orders whose customer is missing from the customers table. Which join should it use with orders on the left?

- **A.** LEFT OUTER JOIN
- **B.** INNER JOIN
- **C.** LEFT ANTI JOIN
- **D.** LEFT SEMI JOIN

<details>
<summary>Answer</summary>

**A. LEFT OUTER JOIN**

It keeps every order and fills customer columns with nulls when there is no match.

Why the others are wrong:

- **B.** It drops orders that have no matching customer
- **C.** It returns only the orders without a match
- **D.** It returns only orders with a match and no customer columns

*Section 3: Data Transformation and Modeling. Review: [Ep 15](https://medium.com/p/9b536198647c).*

</details>


### Question 32

A Python notebook job runs once a night for 20 minutes. The team does not want to size or manage clusters and wants to pay only while the job runs. Which compute fits best?

- **A.** A SQL warehouse
- **B.** A single-node all-purpose cluster with a two-hour auto-termination
- **C.** Serverless compute for jobs
- **D.** An all-purpose cluster that stays on all day

<details>
<summary>Answer</summary>

**C. Serverless compute for jobs**

It starts quickly, scales on its own, and you only pay while the run is going.

Why the others are wrong:

- **A.** A warehouse runs SQL, not a Python notebook
- **B.** You still manage the cluster, and it keeps billing after the job ends until it terminates
- **D.** It bills the whole time it is on, and all-purpose compute is meant for interactive work

*Section 1: Databricks Intelligence Platform. Review: [Ep 2](https://medium.com/p/92849cd50cdf).*

</details>


### Question 33

In a Lakeflow pipeline, clickstream files arrive all day and are only ever appended. Each file should be processed once, incrementally. Which dataset type fits?

- **A.** A materialized view
- **B.** A streaming table
- **C.** A CREATE TABLE AS SELECT snapshot
- **D.** A temporary view

<details>
<summary>Answer</summary>

**B. A streaming table**

A streaming table processes each new input once, which suits append-only ingestion.

Why the others are wrong:

- **A.** It is built for results that are recomputed or refreshed from their sources, like aggregates
- **C.** It is filled once and never picks up new files
- **D.** It stores nothing and recomputes on every read

*Section 3: Data Transformation and Modeling. Review: [Ep 18](https://medium.com/p/8fb790f6f066).*

</details>


### Question 34

You want to compare the duration and status of every task across a job's recent runs side by side. Where do you look?

- **A.** The SQL query history
- **B.** The Spark UI
- **C.** The table's DESCRIBE HISTORY
- **D.** The job's Runs tab, in the matrix view

<details>
<summary>Answer</summary>

**D. The job's Runs tab, in the matrix view**

Each column is a run, with a bar for duration and a cell per task colored by status.

Why the others are wrong:

- **A.** It lists SQL statements, not job runs
- **B.** It shows one application's stages and tasks, not job runs over time
- **C.** It lists changes to one table

*Section 4: Working with Lakeflow Jobs. Review: [Ep 23](https://medium.com/p/c2761a0b32cb).*

</details>


### Question 35

An engineer works in a Databricks Git folder and wants to start a feature without touching main. What should they do first?

- **A.** Copy the notebooks to the Home folder
- **B.** Commit straight to main
- **C.** Open the pull request in Databricks before writing code
- **D.** Create and switch to a new branch in the Git folder

<details>
<summary>Answer</summary>

**D. Create and switch to a new branch in the Git folder**

Work on a branch, then push it and open a pull request.

Why the others are wrong:

- **A.** The copies leave Git, so changes cannot be reviewed or merged
- **B.** That changes main, which is what they want to avoid
- **C.** Pull requests are opened in the Git provider after the branch has commits

*Section 5: Implementing CI/CD. Review: [Ep 26](https://medium.com/p/cbec4992cb0f).*

</details>


### Question 36

In a join stage, one task reads 40 times more data than the median because one customer_id has most of the rows. Which feature splits that partition automatically?

- **A.** Setting shuffle partitions to 1
- **B.** Adaptive Query Execution's skew join handling
- **C.** More driver memory
- **D.** Calling collect() first

<details>
<summary>Answer</summary>

**B. Adaptive Query Execution's skew join handling**

A Q E detects oversized partitions at runtime and splits them into smaller tasks.

Why the others are wrong:

- **A.** One partition puts all the work in a single task
- **C.** The slow task runs on an executor; the driver is not the problem
- **D.** It pulls all data to the driver and makes things worse

*Section 6: Troubleshooting, Monitoring and Optimization. Review: [Ep 29](https://medium.com/p/cb4346e1258a).*

</details>


### Question 37

Another team updates silver.orders with their own pipeline on a schedule you do not know. Your job should start soon after that table changes. Which trigger fits?

- **A.** A file arrival trigger
- **B.** A table update trigger
- **C.** A schedule every 5 minutes
- **D.** Continuous mode

<details>
<summary>Answer</summary>

**B. A table update trigger**

It watches Unity Catalog tables and starts the job when they change.

Why the others are wrong:

- **A.** It watches a storage location for new files, not a table
- **C.** It runs whether or not anything changed, and you guess the timing
- **D.** It keeps a run going all the time, whether or not the table changed

*Section 4: Working with Lakeflow Jobs. Review: [Ep 23](https://medium.com/p/c2761a0b32cb).*

</details>


### Question 38

A table is clustered by order_date with liquid clustering. Queries now mostly filter on customer_id. How do you change the clustering?

- **A.** Add ZORDER BY to every query
- **B.** Run VACUUM
- **C.** Recreate the table partitioned by customer_id
- **D.** ALTER TABLE ... CLUSTER BY (customer_id)

<details>
<summary>Answer</summary>

**D. ALTER TABLE ... CLUSTER BY (customer_id)**

Liquid clustering keys can be changed in place; later writes and optimize use the new key.

Why the others are wrong:

- **A.** Z-order is a table operation, not a query option, and it cannot be combined with liquid clustering
- **B.** Vacuum deletes old files; it does not change layout
- **C.** Partitioning a high-cardinality key creates many small files, and you do not need to rebuild

*Section 6: Troubleshooting, Monitoring and Optimization. Review: [Ep 31](ep31-liquid-clustering.md).*

</details>


### Question 39

Group analysts must read every current and future table in freshcart.gold. Which grants are needed?

- **A.** Make analysts the owner of the schema
- **B.** USE CATALOG on freshcart, plus USE SCHEMA and SELECT on freshcart.gold
- **C.** SELECT on each table one by one
- **D.** ALL PRIVILEGES on the metastore

<details>
<summary>Answer</summary>

**B. USE CATALOG on freshcart, plus USE SCHEMA and SELECT on freshcart.gold**

Select on the schema covers every table in it now and later, and the use privileges let them reach it.

Why the others are wrong:

- **A.** Ownership gives far more than read access
- **C.** New tables would need new grants every time
- **D.** That is far more than read access, and it is not how you grant reads

*Section 7: Governance and Security. Review: [Ep 34](ep34-grant-revoke-deny.md).*

</details>


### Question 40

In a medallion architecture, where should deduplication, type casting, and basic cleaning usually happen?

- **A.** Silver
- **B.** A landing volume
- **C.** Gold
- **D.** Bronze

<details>
<summary>Answer</summary>

**A. Silver**

Silver is the cleaned, validated version of the raw data.

Why the others are wrong:

- **B.** That is where raw files sit before ingestion
- **C.** Gold holds business-level aggregates built on top of clean silver data
- **D.** Bronze keeps raw data as it arrived, so you can always reprocess it

*Section 1: Databricks Intelligence Platform. Review: [Ep 1](https://medium.com/p/d818c2f49355).*

</details>


### Question 41

A bug was fixed and the engineer must load the same 40 files again with COPY INTO. Running the same command again loads nothing. What should they do?

- **A.** Run OPTIMIZE, then COPY INTO
- **B.** Switch to Auto Loader with the same checkpoint
- **C.** Rename the target table
- **D.** Add COPY_OPTIONS ('force' = 'true')

<details>
<summary>Answer</summary>

**D. Add COPY_OPTIONS ('force' = 'true')**

force tells copy into to load the files again even though it has seen them.

Why the others are wrong:

- **A.** Optimize compacts files in the table; it does not reset what copy into has loaded
- **B.** The checkpoint also remembers the files, so it would skip them too
- **C.** Copy into tracks loaded files per table, so this breaks things rather than fixing the load

*Section 2: Data Ingestion and Loading. Review: [Ep 7](https://medium.com/p/6eb2460c0703).*

</details>


### Question 42

Before changing silver.orders, a team needs to see which downstream tables and dashboards read from it. Which Unity Catalog feature shows that, captured automatically?

- **A.** The query profile
- **B.** Data lineage
- **C.** DESCRIBE HISTORY
- **D.** The information_schema.table_privileges view

<details>
<summary>Answer</summary>

**B. Data lineage**

Lineage records which tables, notebooks, jobs, and dashboards read and write each table.

Why the others are wrong:

- **A.** It explains one query's performance
- **C.** It lists writes to this table, not who reads it
- **D.** It shows grants, not dependencies

*Section 7: Governance and Security. Review: [Ep 36](ep36-abac-policies.md).*

</details>


### Question 43

A GitHub Actions workflow deploys a bundle as a service principal. Where should that service principal's OAuth secret be kept?

- **A.** In a notebook widget default
- **B.** In databricks.yml
- **C.** In a .env file committed to the repo
- **D.** In GitHub Actions secrets, passed to the CLI as environment variables

<details>
<summary>Answer</summary>

**D. In GitHub Actions secrets, passed to the CLI as environment variables**

The secret stays encrypted and never lands in the repository.

Why the others are wrong:

- **A.** Anyone who can see the notebook can read it
- **B.** Bundle files are committed, so the secret would be in Git
- **C.** Committed files are readable by everyone with repo access

*Section 5: Implementing CI/CD. Review: [Ep 28](https://medium.com/p/0868d45c3917).*

</details>


### Question 44

Two daily extracts have the same columns, but in a different order. In PySpark, which method combines all their rows safely?

- **A.** df1.unionByName(df2)
- **B.** df1.intersect(df2)
- **C.** df1.union(df2)
- **D.** df1.join(df2)

<details>
<summary>Answer</summary>

**A. df1.unionByName(df2)**

It matches columns by name, so the order does not matter.

Why the others are wrong:

- **B.** It keeps only rows found in both
- **C.** union matches by position, so values land in the wrong columns
- **D.** A join combines columns side by side, not rows

*Section 3: Data Transformation and Modeling. Review: [Ep 15](https://medium.com/p/9b536198647c).*

</details>


### Question 45

A team uses a Lakeflow Connect managed connector to ingest an on-premises SQL Server database. Besides the ingestion pipeline, which component extracts snapshots and change data from the database?

- **A.** OpenSharing, formerly Delta Sharing
- **B.** An ingestion gateway
- **C.** A file arrival trigger
- **D.** A SQL warehouse

<details>
<summary>Answer</summary>

**B. An ingestion gateway**

Database connectors use a gateway that reads snapshots and changes and stages them for the pipeline.

Why the others are wrong:

- **A.** It shares data out to others; it does not ingest from SQL Server
- **C.** It starts jobs when files land; it does not read databases
- **D.** A warehouse runs SQL queries; it does not extract from the source

*Section 2: Data Ingestion and Loading. Review: [Ep 11](https://medium.com/p/4c73a723ba8b).*

</details>

## Answer key

<details>
<summary>Show all 45 answers</summary>

| # | Answer | Section | Review |
|---|---|---|---|
| 1 | B | S4 | [Ep 22](https://medium.com/p/137d1a5d75d7) |
| 2 | C | S4 | [Ep 24](https://medium.com/p/d05b6420dba4) |
| 3 | C | S7 | [Ep 33](ep33-managed-vs-external.md) to 36 |
| 4 | A | S4 | [Ep 22](https://medium.com/p/137d1a5d75d7) |
| 5 | A | S5 | [Ep 27](https://medium.com/p/767cef120b88) |
| 6 | C | S3 | [Ep 16](https://medium.com/p/22745635ae73) |
| 7 | D | S2 | [Ep 9](https://medium.com/p/338e4987ee02) |
| 8 | B | S4 | [Ep 22](https://medium.com/p/137d1a5d75d7) |
| 9 | A | S2 | [Ep 9](https://medium.com/p/338e4987ee02) |
| 10 | C | S1 | [Ep 3](https://medium.com/p/ddd07ff079e7) |
| 11 | C | S7 | [Ep 33](ep33-managed-vs-external.md) to 36 |
| 12 | C | S3 | [Ep 17](https://medium.com/p/846e77751739) |
| 13 | C | S4 | [Ep 24](https://medium.com/p/d05b6420dba4) |
| 14 | B | S5 | [Ep 28](https://medium.com/p/0868d45c3917) |
| 15 | D | S3 | [Ep 14](https://medium.com/p/3669569cb165) |
| 16 | D | S3 | [Ep 19](https://medium.com/p/5b48f2d240b5) |
| 17 | C | S2 | [Ep 9](https://medium.com/p/338e4987ee02) |
| 18 | A | S2 | [Ep 6](https://medium.com/p/396cb3ec529f) and 12 |
| 19 | A | S3 | [Ep 16](https://medium.com/p/22745635ae73) |
| 20 | B | S7 | [Ep 35](ep35-row-filters-column-masks.md) |
| 21 | D | S2 | [Ep 10](https://medium.com/p/213b9ae7bb28) |
| 22 | A | S7 | [Ep 33](ep33-managed-vs-external.md) |
| 23 | D | S3 | [Ep 18](https://medium.com/p/8fb790f6f066) |
| 24 | A | S6 | [Ep 30](ep30-spark-ui.md) |
| 25 | D | S7 | [Ep 34](ep34-grant-revoke-deny.md) |
| 26 | C | S5 | [Ep 26](https://medium.com/p/cbec4992cb0f) |
| 27 | B | S6 | [Ep 31](ep31-liquid-clustering.md) |
| 28 | A | S2 | [Ep 6](https://medium.com/p/396cb3ec529f) |
| 29 | A | S2 | [Ep 8](https://medium.com/p/5a89427fad5c) |
| 30 | C | S1 | [Ep 4](https://medium.com/p/79e69e1527d4) |
| 31 | A | S3 | [Ep 15](https://medium.com/p/9b536198647c) |
| 32 | C | S1 | [Ep 2](https://medium.com/p/92849cd50cdf) |
| 33 | B | S3 | [Ep 18](https://medium.com/p/8fb790f6f066) |
| 34 | D | S4 | [Ep 23](https://medium.com/p/c2761a0b32cb) |
| 35 | D | S5 | [Ep 26](https://medium.com/p/cbec4992cb0f) |
| 36 | B | S6 | [Ep 29](https://medium.com/p/cb4346e1258a) |
| 37 | B | S4 | [Ep 23](https://medium.com/p/c2761a0b32cb) |
| 38 | D | S6 | [Ep 31](ep31-liquid-clustering.md) |
| 39 | B | S7 | [Ep 34](ep34-grant-revoke-deny.md) |
| 40 | A | S1 | [Ep 1](https://medium.com/p/d818c2f49355) |
| 41 | D | S2 | [Ep 7](https://medium.com/p/6eb2460c0703) |
| 42 | B | S7 | [Ep 36](ep36-abac-policies.md) |
| 43 | D | S5 | [Ep 28](https://medium.com/p/0868d45c3917) |
| 44 | A | S3 | [Ep 15](https://medium.com/p/9b536198647c) |
| 45 | B | S2 | [Ep 11](https://medium.com/p/4c73a723ba8b) |

</details>

## Where the questions are in the video

| Time | |
|---|---|
| 0:00 | How to take this test |
| 0:35 | Question 1 |
| 4:36 | Question 5 |
| 9:59 | Question 10 |
| 15:10 | Question 15 |
| 20:40 | Question 20 |
| 25:50 | Question 25 |
| 31:10 | Question 30 |
| 36:25 | Question 35 |
| 41:40 | Question 40 |
| 46:43 | Question 45 |
| 47:53 | Your score |
| 48:13 | Next step and answer key |

Next: Practice Test 2, 45 new questions.

---

*Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions are used; every question is original.*
