# Episode 15: Joins and unions: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

Two DataFrames have the same columns, but in a different order. Which method combines their rows correctly?

Union? Union all? Union by name? Or a join?

Hold your answer. We are going to watch union get it wrong.

This is episode fifteen: joins and unions.

Joins first. An inner join keeps rows that match on both sides.

Order items join products, on the product ID. Group by category, and sum the line totals.

Pantry comes first, at seven thousand eight hundred and seventy four dollars.

A left join keeps every row from the left side, even with no match.

Customers left join orders. Where the order ID is null, the customer has never ordered.

Two hundred and forty five customers without a single order. That is how you find what is missing.

Some joins need more than one key. Here is a small returns table: order, product and quantity returned.

Join it to order items on the order ID and the product ID. Both must match.

Three returns, but only two match a real order line. One key alone would have matched the wrong rows.

A cross join pairs every row with every row. Twenty products, six cities. One hundred and twenty combinations.

Useful for a grid. Dangerous on big tables.

Now broadcast. Products is tiny. So send a full copy to every worker, and the big table never moves.

In PySpark, wrap it in F dot broadcast. Explain shows the plan: a broadcast hash join.

Spark also does this by itself when a table is small enough. More on that threshold in episode twenty.

Unions stack rows. Customers one to three, union customers two to four.

Union removes duplicates. Three rows.

Union all keeps them. Six rows. It is faster, because it skips the duplicate check.

And the trap. Two DataFrames. The first has customer code, then city. The second has city, then customer code.

Union matches columns by position, not by name.

Look at the second row. Calgary sits in the customer code column. No error. Just wrong data.

Union by name matches on the column names. C two and Calgary land where they belong.

Back to the question. Same columns, different order.

Union by name. Answer C.

Union and union all both match by position. A join puts columns side by side, not rows.

Two quick questions. Pause after each one.

One. Which join keeps every customer, even those with no orders?

A left join, with customers on the left.

Two. UNION or UNION ALL: which one keeps duplicate rows?

UNION ALL.

That is joins and unions: inner, left, multi key, cross, broadcast, and union by name. The notebook is in the repo, linked below.

Next episode: removing duplicates and aggregating. Drop duplicates versus row number. Subscribe so you do not miss it.
