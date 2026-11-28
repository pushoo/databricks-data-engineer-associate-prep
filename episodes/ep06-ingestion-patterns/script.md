# Episode 6: Ingestion patterns: batch, incremental, streaming: narration

Recorded in five chunks. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

New order files land in cloud storage every hour. Each run should load only the files that arrived since the last run. Which ingestion pattern is that?

A full batch reload? Incremental ingestion? A one-time upload? Or a view?

Hold your answer. This episode gives you the three patterns behind every ingestion question.

This is episode six: ingestion patterns.

We are now in section two, data ingestion and loading. It is twenty-one percent of the exam.

Ingestion means getting raw data into Delta tables. And there are three ways to do it.

Pattern one: batch. Read everything in the source, every time.

Pattern two: incremental. Remember what you already loaded, and read only what is new.

Pattern three: streaming. Keep running, and load new data as it arrives.

Let me show batch first, in our Free Edition workspace.

The landing volume has the folders from episode two. Orders has one file today.

You can add files by hand too. Open the volume and click Upload to this volume.

To look inside a file, use read files. Give it a path and a format.

It returns the rows with the types inferred. It also adds a rescued data column. More on that in episode nine.

To load it, wrap that in create table as select. One statement, and products is a Delta table with twenty rows.

Now orders, the same way. One file, two hundred and six rows.

That is a batch load. Simple, and fine for small reference data.

But here is the catch. Tomorrow a second file lands.

Run the same statement again and it reads both files. Four hundred and twelve rows written, to add two hundred and six new ones.

Every run gets slower, and you pay to reprocess old data.

Incremental ingestion fixes that. The loader keeps track of the files it has seen, and skips them.

On Databricks, two tools do this for files: copy into, and Auto Loader. They are the next three episodes.

Streaming goes one step further. The same incremental logic, but it does not wait for a schedule.

One thing to know for the exam: incremental does not have to mean always on.

A stream can wake up, load whatever is new, and stop. That is how we will run Auto Loader.

So how do you choose? Ask two questions.

How fresh must the data be? And how much of it keeps arriving?

Small files that rarely change: batch is fine.

Files that keep arriving: incremental.

Data needed within seconds: streaming.

Back to the question. Files land every hour, and each run loads only the new ones.

That is incremental ingestion. Answer B.

A full batch reload reads old files again. An upload is manual. And a view loads nothing.

Two quick questions. Pause after each one.

One. Which function lets you query files in a volume directly with SQL?

Read files.

Two. A table is rebuilt from every source file on each run. Which pattern is that?

Batch. A full reload.

That is the map: batch, incremental, streaming. The notebook for this episode is in the repo, linked below.

Next episode: copy into, the simplest incremental loader. Subscribe so you do not miss it.
