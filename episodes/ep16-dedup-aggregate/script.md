# Episode 16: Deduplication and aggregation: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

An orders table has duplicates. For each order ID you must keep the most recent row. Which approach is correct?

Drop duplicates on order ID? Row number over a window partitioned by order ID, ordered by time descending, keeping row one? Distinct? Or a group by with count?

Hold your answer. We are going to count the duplicates first.

This is episode sixteen: deduplication and aggregation.

Silver orders. Count the rows, and count the distinct order IDs.

Six hundred and eighteen rows. Six hundred orders. Eighteen extra rows.

Group by order ID, having count greater than one. Eighteen orders, two copies each.

In PySpark, three counts. Count: six hundred and eighteen. Distinct: six hundred. Drop duplicates on order ID: six hundred.

Distinct removes rows that are identical in every column. Here the copies are exact, so it works.

Drop duplicates with a subset compares only those columns. But if the copies differ, it keeps one of them, and you do not choose which.

When you need to choose, use a window.

Partition by order ID, order by the order time, descending.

Row number gives one, two, three inside each order. Keep row number one, and drop the helper column.

That is the latest version of every order. On purpose, every time.

Write it to orders clean. Six hundred rows.

Now aggregate. Group by status.

Count of rows gives orders. Count distinct customer ID gives exact customers. Approx count distinct gives an estimate.

Delivered: three hundred and fifty eight orders, from one hundred and seventy four customers. The estimate says one hundred and sixty six.

Cancelled: sixty nine exact, sixty seven estimated. Placed: seventy seven exact, eighty estimated.

Close, but not equal. On billions of rows the estimate is much faster, and uses far less memory. That is the trade.

A few more aggregates on order items. Average line total, fourteen dollars eighty one. Total revenue, twenty seven thousand eight hundred and thirty nine dollars.

And summary, in PySpark. Count, mean, standard deviation, minimum, quartiles and maximum, for every column you pass. One thousand eight hundred and eighty order lines.

Back to the question. Keep the most recent row per order.

Row number over a window, ordered by time descending, keep row one. Answer B.

Drop duplicates keeps one row per order, but not necessarily the latest.

Two quick questions. Pause after each one.

One. Which function gives a fast estimate of distinct values?

Approx count distinct.

Two. Which removes only rows identical in every column?

Distinct.

That is deduplication and aggregation: drop duplicates, row number, and approx count distinct. The notebook is in the repo, linked below.

Next episode: Lakeflow Spark Declarative Pipelines. A bronze to gold pipeline, built live. Subscribe so you do not miss it.
