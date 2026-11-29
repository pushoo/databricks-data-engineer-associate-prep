# Episode 20: Spark settings: shuffle partitions, broadcast threshold, AQE: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

You join a large table to a small one that is under ten megabytes. You give no hints. Which join strategy does Spark pick?

A broadcast hash join? A sort merge join? A shuffle hash join? Or a cartesian product?

Hold your answer. We are going to change a few settings and measure.

This is episode twenty: Spark settings.

Three settings come up on the exam. Shuffle partitions. The broadcast join threshold. And adaptive query execution.

First, where you can change them. On Databricks serverless, the platform manages the cluster for you.

Read spark dot sql dot shuffle dot partitions. It says auto. Serverless picks the number for you.

You can still set it, for this session. Set it to eight, and read it back: eight.

Now try to set the executor memory. It fails. Config not available.

On serverless, memory and cluster size are not yours to tune. On classic compute, executor and driver memory are set when the cluster starts, not in a notebook.

So to see these settings work, we go to the local lab from episode one. Spark running locally on four cores, and three million orders.

A group by customer, with the default of two hundred shuffle partitions, and adaptive execution off.

Two hundred tasks after the shuffle. About one point one seconds.

Set shuffle partitions to eight. Eight tasks. About a fifth of a second. Same result, five times faster.

On small data, two hundred partitions means two hundred tiny tasks, and the overhead wins.

On huge data, too few partitions means each task is too big, and spills to disk. The right number depends on the data.

Now turn adaptive query execution on.

Back at two hundred partitions, Spark looks at the real shuffle sizes, and coalesces them. One partition. About a fifth of a second again.

Adaptive query execution makes these choices at run time. It merges small partitions, splits skewed ones, and can switch the join strategy.

It is on by default in modern Spark, and on Databricks.

Last, the broadcast join threshold. Read it: ten megabytes, the default.

Join three million orders to twenty products. The plan shows a broadcast hash join. The small table is copied to every worker, and the big one never moves.

Set the threshold to minus one, which turns automatic broadcast off. Same join. Now a sort merge join. Both sides are shuffled and sorted.

Back to the question. A small side under ten megabytes, no hints.

A broadcast hash join. Answer A.

Sort merge is what you get when both sides are large, or broadcast is turned off.

Two quick questions. Pause after each one.

One. Which feature merges small shuffle partitions at run time?

Adaptive query execution.

Two. On serverless, can you set executor memory from a notebook?

No. The platform manages it.

That is Spark tuning: shuffle partitions, broadcast threshold, and adaptive execution. The notebook and the local lab script are in the repo, linked below.

And that completes section three. Next, section four: running pipelines in production with Lakeflow Jobs. Subscribe so you do not miss it.
