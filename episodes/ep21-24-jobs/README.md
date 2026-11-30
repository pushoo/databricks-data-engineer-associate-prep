# Ep 21 to 24: FreshCart job notebooks

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Import these into your workspace (for example `/Workspace/Users/<you>/freshcart_jobs`) and build the job in the Jobs UI as shown in the episodes.

| File | Task | Used in |
|---|---|---|
| `land_batch.py` | Writes one FreshCart orders batch into `/Volumes/freshcart/raw/landing/orders/`. Widgets: `batch_id`, `fail_first_attempt` (for the retry demo), `slow_seconds`, `fail`. Sets the task values `new_rows` and `batch_file` | Ep 21 to 24, 29 |
| `check_orders.py` | Reads the task values from `land_batch` and prints row counts of the pipeline tables | Ep 22, 24 |
| `check_orders.sql` | SQL file task: latest rows of `freshcart.pipeline.daily_orders` | Ep 21 |
| `no_new_data.py` | The "false" branch of the If/else task | Ep 22 |
| `cleanup.py` | Run if "All done": removes the retry markers | Ep 22 |
| `backfill_batch.py` | The nested task of the For each loop, one batch ID per iteration | Ep 22 |
| `freshcart_gen.py` | The FreshCart data generator, imported by `land_batch` | All |

Free Edition limits: serverless only, at most 5 concurrent job tasks, so keep the For each concurrency at 1 or 2.
