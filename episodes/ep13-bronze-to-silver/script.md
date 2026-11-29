# Episode 13: Bronze to silver: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

In a silver table, empty email strings must become null. Which expression does that?

Lower of email? Null if, of trim email and an empty string? Coalesce of email and an empty string? Or cast email as string?

Hold your answer. We are going to clean some messy customers.

This is episode thirteen: bronze to silver.

Bronze keeps data as it arrived. Silver is the same data, cleaned and typed, ready to join.

Look at six FreshCart customers in bronze.

Missing emails. Emails in capitals, with spaces around them. Cities in lower case. And signup dates in three different formats.

Count it. Five hundred rows. Four hundred and sixty eight emails that are not null. And twelve distinct cities, for what should be six.

Now one create table statement fixes all of it.

Cast the customer ID to big int.

Trim the full name.

For the email: trim it, lower it, and wrap it in null if. An empty string becomes a real null.

For the city: trim and init cap. Every spelling of Toronto becomes one value.

For the date: try to date, once per format, inside coalesce. The first format that parses wins. Try to date returns null instead of failing.

And keep only rows with a customer ID.

Run the same checks on silver. Five hundred rows. Six distinct cities. And five hundred signup dates parsed. None lost.

The same six customers, side by side with bronze. Clean emails, proper cities, real dates.

The same cleanup works in PySpark. This time for orders.

With column, cast the order ID and customer ID to big int. To timestamp on the order time. Lower and trim on the status.

Then drop N A, on the order ID only. Rows without an order ID are removed.

Write it with mode overwrite, and overwrite schema set to true, because the column types changed.

Print schema shows the new types. And the table has six hundred and eighteen rows.

Six hundred and eighteen, for six hundred orders. Some orders arrived twice. We deal with those duplicates in episode sixteen.

Back to the question. Empty email strings must become null.

Null if, of trim email and an empty string. Answer B.

Coalesce does the opposite. It turns nulls into a value.

Two quick questions. Pause after each one.

One. A date column has two formats. Which pattern parses both without failing?

Coalesce of try to date, once per format.

Two. In PySpark, how do you remove rows where only the order ID is null?

Drop N A, with subset set to order ID.

That is bronze to silver: trim, lower, cast, and parse, in SQL and PySpark. The notebook is in the repo, linked below.

Next episode: columns, rows and arrays in PySpark. Subscribe so you do not miss it.
