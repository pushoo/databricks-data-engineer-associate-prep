# Episode 18: Gold objects: table, view, materialized view, streaming table: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

A dashboard needs a stored aggregate that Databricks keeps up to date, refreshing incrementally where it can, with no pipeline code for you to manage. Which object do you create?

A table? A view? A materialized view? Or a streaming table?

Hold your answer. We are going to build all four on the same data.

This is episode eighteen: gold layer objects.

Start with a sales table in a new gold schema. Order ID, product ID and line total, from silver order items.

Now four objects, each with the same query: the number of lines, and the total revenue.

A table. Create table as select. It stores the result once, as a snapshot.

A view. Create view. It stores only the query. Nothing is computed until someone reads it.

A materialized view. It stores the result, like a table, and knows how to refresh it. Databricks creates a serverless pipeline for it behind the scenes.

A streaming table, reading from stream of sales. It processes each new row once, and remembers where it stopped.

Query all four. One thousand eight hundred and eighty lines. Twenty seven thousand eight hundred and thirty nine dollars. All the same.

Now add one sale. Order nine nine nine nine, one hundred dollars.

Query again.

The view says one thousand eight hundred and eighty one, and the new revenue. It ran the query just now.

The table, the materialized view and the streaming table still say one thousand eight hundred and eighty. They hold stored results.

Refresh the materialized view, and refresh the streaming table.

Query a last time. The materialized view and the streaming table now see the new sale.

The table still says one thousand eight hundred and eighty. Nothing refreshes a table. You rewrite it yourself.

So here is the table to remember.

A view is always fresh, but it pays the full cost on every read.

A table is fast to read, but frozen until you rewrite it.

A materialized view is fast to read, and refreshes on demand or on a schedule. Where it can, the refresh is incremental.

A streaming table is for data that only grows. New rows are processed once. If old source rows are updated or deleted, a streaming table does not go back and change them.

For gold aggregates, the usual choice is a materialized view.

Back to the question. A stored aggregate, kept up to date, refreshed incrementally where possible, no pipeline code to manage.

A materialized view. Answer C.

A view stores nothing. A table never refreshes. A streaming table only appends new rows.

Two quick questions. Pause after each one.

One. Which object always shows the latest data, but recomputes on every read?

A view.

Two. Which object is built for sources that only grow, and does not go back for updated rows?

A streaming table.

That is gold objects: table, view, materialized view and streaming table, side by side. The notebook is in the repo, linked below.

Next episode: data quality. Expectations, and CHECK constraints on Delta tables. Subscribe so you do not miss it.
