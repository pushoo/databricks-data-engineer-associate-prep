# Episode 7: COPY INTO: narration

Recorded in five chunks. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

A copy into command loaded fifty files into a table. An hour later it runs again, and no new files have arrived. What happens?

All fifty files load again? The command fails? Nothing is loaded? Or the table is overwritten?

Hold your answer. In four minutes you will have seen it run.

This is episode seven: copy into.

Copy into is a SQL command. It loads files from a storage location into a Delta table.

And it is incremental. It skips files it has already loaded.

Here is the shape. Copy into a table, from a path, with a file format.

Format options control how the files are read. Copy options control the load.

The target table must exist. But it can be empty, with no columns at all.

So first, create table, with just a name.

Then copy into customers, from the customers folder in our volume. File format: CSV.

Header is true. Infer schema is true. And merge schema is true, so the empty table takes its columns from the file.

Run it. Five hundred rows inserted.

Now run the exact same command again.

Zero rows. Nothing was loaded twice.

That is the word to remember: idempotent. Run it once or ten times, and the result is the same.

How does it know? Copy into keeps track of the files it has loaded into that table.

Same thing with orders. JSON this time. Two hundred and six rows on the first run. Zero on the second.

And look at the schema. The nested fields came in as a struct and an array.

What if you really want to load a file again? Add the copy option force.

Force ignores the tracking and loads everything. Now the table has four hundred and twelve rows, but only two hundred distinct orders.

Duplicates. So use force with care. I used restore, from episode four, to undo it.

Two more clauses to recognize.

Pattern takes a glob, to pick files by name. Files takes an explicit list.

And you can select from the path, to cast or pick columns while loading.

Here, order ID becomes a big int, and order timestamp becomes a real timestamp.

And when a new file lands? The same command loads only that file. We will test that next episode, side by side with Auto Loader.

So when should you use it? Copy into is good for simple, scheduled loads in SQL.

For a very large number of files, the docs point you to Auto Loader. And for SQL users, Databricks recommends streaming tables for more scalable ingestion.

Back to the question. Copy into runs again and no new files have arrived.

Nothing is loaded. Answer C.

Files that were already loaded are skipped. No duplicates, and no error.

Two quick questions. Pause after each one.

One. Which copy option loads files even if they were loaded before?

Force.

Two. You create an empty table with no columns. Which copy option lets copy into set the schema from the files?

Merge schema.

That is copy into: SQL, idempotent, and it remembers its files. The notebook is in the repo, linked below.

Next episode: Auto Loader, the tool built for files that never stop arriving. Subscribe so you do not miss it.
