# Episode 9: Auto Loader schema enforcement and evolution: narration

Recorded in five chunks. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

An Auto Loader stream uses the default schema evolution mode. A file arrives with a new column. What happens?

The column is ignored? The stream fails, and picks up the column after a restart? The values go to the rescued data column? Or the table is dropped?

Hold your answer. We are going to break a stream and watch.

This is episode nine: schema enforcement and evolution.

Two words first. Enforcement means the table rejects data that does not match its schema.

Evolution means the schema changes to fit the new data.

Last episode our stream loaded two files. Today batch three lands, and it has a new field: coupon code.

Run the stream. It fails. Unknown field exception.

Read the message. Encountered unknown fields: coupon code. And: can be fixed by an automatic retry.

Before it stopped, Auto Loader did one useful thing. It saved a new schema version, with coupon code in it.

That is the default mode, add new columns. Fail once, update the schema, and continue after a restart.

So restart it. And it fails again, with a different error.

A schema mismatch when writing to the Delta table. That is enforcement. The table has no coupon code column.

The message tells you the fix: set merge schema to true on the write.

Add that option and restart. Six hundred and eighteen rows, and the table has the new column.

Old rows show null. Batch three has the coupons.

There are three other modes. I started one stream for each, before the new column arrived.

Rescue. The stream does not fail, and the schema never changes.

The new values land in the rescued data column, as JSON, next to the path of the file they came from.

Fail on new columns. The stream fails, and it keeps failing on every restart, until you fix the schema yourself.

And none. The stream keeps running. The new column is ignored, and nothing is rescued.

Same file, four modes, four outcomes.

Which one is the default? If Auto Loader infers the schema: add new columns. If you provide the schema yourself: none.

Now the rescued data column itself.

It catches three things: columns missing from the schema, values of the wrong type, and column names that differ in case.

So unexpected data is kept, not lost. You can query it later.

If you already know a type, give Auto Loader a schema hint. For example, order ID is a big int.

And in production, run the stream as a job, so it restarts by itself after a schema change.

Back to the question. Default mode, and a new column arrives.

The stream fails, the schema is updated, and the column is picked up after a restart. Answer B.

Ignoring the column is none mode. Sending it to the rescued data column is rescue mode.

Two quick questions. Pause after each one.

One. Which mode keeps the stream running and saves new columns as JSON?

Rescue.

Two. The stream restarted, but the write to the Delta table fails with a schema mismatch. Which option fixes it?

Merge schema, set to true.

That is schema evolution: four modes, one rescued data column, and merge schema on the write. The notebook is in the repo, linked below.

Next episode: nested JSON. Structs, arrays and explode. Subscribe so you do not miss it.
