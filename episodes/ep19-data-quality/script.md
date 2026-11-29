# Episode 19: Data quality: expectations and constraints: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

A pipeline expectation is declared with on violation drop row. What happens to rows that fail it?

The pipeline stops? The rows are removed, and counted in the data quality metrics? The rows are written, with a warning? Or the rows go to the rescued data column?

Hold your answer. We are going to read the metrics from our pipeline.

This is episode nineteen: data quality.

There are two places to check data quality on Databricks. Expectations, inside a pipeline. And constraints, on a Delta table.

An expectation is a rule on each row, with one of three actions.

No action: warn. The row is kept, and the failure is counted.

Drop row: the row is removed, and counted.

Fail update: one bad row stops the update. Nothing is written.

Our silver table from episode seventeen has one of each.

Open orders silver in the pipeline. Five hundred and seventy nine rows written. Thirty nine dropped.

Known coupon, drop row: thirty nine failed records, six point three percent. Those are the dropped rows.

Not cancelled, warn: one hundred and twenty nine failed records. Kept, and still in silver.

Valid order ID, fail update: zero failures. If even one order ID were null, the whole update would stop.

The graph shows the same thing on the silver node. Dropped rows, and warnings.

Every count comes from the pipeline event log, so you can query data quality over time.

Now constraints. They live on a Delta table, outside any pipeline.

Make a copy of the silver customers: customers D Q.

Alter column customer ID, set not null.

Insert a customer with a null ID. It fails. Delta not null constraint violated.

Next, a CHECK constraint. Add constraint positive ID: customer ID must be greater than zero.

When you add it, Delta checks the existing rows first. All five hundred pass, so it is accepted.

Insert customer minus five. It fails. CHECK constraint positive ID violated, by a row with customer ID minus five.

The constraint is stored as a table property. Show table properties: delta constraints positive ID, customer ID greater than zero.

And the count is still five hundred. Neither bad row got in.

The difference for the exam. A constraint rejects the whole write. The transaction fails, and nothing is committed.

An expectation works row by row inside a pipeline, and you choose: warn, drop, or fail.

Back to the question. On violation drop row.

The rows are removed, and counted in the data quality metrics. Answer B.

Stopping the pipeline is fail update. Writing with a warning is the default, with no action.

Two quick questions. Pause after each one.

One. Which expectation action keeps failing rows and only records them?

Warn. The default, with no on violation clause.

Two. A CHECK constraint is violated by one row in an insert of a thousand. What is written?

Nothing. The whole insert fails.

That is data quality: expectations in pipelines, and constraints on tables. The notebook is in the repo, linked below.

Next episode: Spark settings. Shuffle partitions, the broadcast threshold, and adaptive query execution. Subscribe so you do not miss it.
