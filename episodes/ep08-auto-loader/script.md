# Episode 8: Auto Loader basics: narration

Recorded in five chunks. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

Thousands of JSON files land in cloud storage every hour, and the schema changes now and then. Which tool does Databricks recommend to load them incrementally?

Copy into? Auto Loader? The upload button? Or a full reload on a schedule?

Hold your answer. You are about to build the right one.

This is episode eight: Auto Loader.

Auto Loader incrementally processes new files as they arrive in cloud storage.

It is a Structured Streaming source, and its name in code is cloud files.

Here is the whole stream. Read it top to bottom.

Read stream, format cloud files. That one line makes it Auto Loader.

Cloud files dot format is JSON. That is the format of the files themselves.

Schema location is a folder where Auto Loader saves the schema it infers.

Load, with the source folder.

Then write stream. Checkpoint location is where the stream remembers its progress.

Trigger, available now. Process everything that is new, then stop.

And to table. The target is a Delta table called orders, in the bronze schema.

Run it. One file in the folder, and the table has two hundred and six rows.

Run it again. Still two hundred and six. Nothing was read twice.

Why? Look at the checkpoint folder. Offsets, commits, sources, and the saved schema.

Auto Loader records every file it discovers there, so each file is processed exactly once.

Now a new file lands. Batch two, from the generator.

Run the stream again. Four hundred and twelve rows. Only the new file was read.

Copy into does the same. Run it now, and it inserts two hundred and six rows.

The difference is where the memory lives. Copy into tracks files for the table. Auto Loader tracks them in the checkpoint.

One surprise. Look at the table schema.

Every column is a string. Even order ID. Even the nested items.

For JSON and CSV, Auto Loader infers every column as a string by default.

Want real types? Set cloud files dot infer column types to true. Now order ID is a big int, and items is an array.

There is also an extra column: rescued data. It catches values that do not fit the schema. That is the next episode.

On serverless compute, you must set the trigger yourself. Available now is the one to use.

And for production, Databricks recommends Auto Loader inside Lakeflow pipelines, which manage the schema and checkpoint for you.

One more exam point: how Auto Loader finds new files. By default, it uses directory listing. It lists the input folder on every run, and needs no extra setup. File notification mode uses cloud storage events instead. It scales better for large folders, and Databricks now recommends it, with file events turned on. You can switch modes and still load each file exactly once.

Back to the question. Thousands of files an hour, and a schema that changes.

Auto Loader. Answer B.

It scales to millions of files per hour, and it handles schema changes. Copy into is for simpler loads.

Two quick questions. Pause after each one.

One. What is the format name for an Auto Loader stream?

Cloud files.

Two. Which option tells Auto Loader where to store the inferred schema?

Cloud files dot schema location.

That is Auto Loader: cloud files, a schema location, a checkpoint, and available now. The notebook is in the repo, linked below.

Next episode: a new column shows up, and the stream fails. On purpose. Subscribe so you do not miss it.
