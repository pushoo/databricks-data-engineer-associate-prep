# Ep 21 to 30: recording log

Screen recordings made on 29 Nov 2026 (Toronto time). Claude drove Chrome and VS Code; the recordings are on the Mac Desktop. Numbers below are what appeared on screen, for filling the `[N]` placeholders in `ep21-30-scripts-draft.md`.

| Ep | Recording | Status |
|---|---|---|
| 21 | Screen Recording 11.48.55 AM (first take at the start is aborted, real take from about 11:50) | Recorded |
| 22, 23, 24 | One take, 12:06 to 12:32 | Recorded |
| 26 | 12:53 to 12:59 | Recorded |
| 27 | 13:05 to 13:09 | Recorded |
| 29 | Run history being created | Next |
| 25 | Needs GitHub linked in Databricks (user's OK) | Blocked |
| 28 | Needs a GitHub secret the user adds | Blocked |
| 30 | Needs one Terminal command on the Mac for the local Spark UI | Blocked |

## Facts for the scripts

**Ep 21.** Job `freshcart_daily`: land_batch (notebook, batch_id 4) then run_pipeline then check_orders and check_orders_sql in parallel then refresh_dashboard. Run 2 min 11 s: land_batch 16.8 s (206 new rows), pipeline 1 min 12 s, checks 20.1 s and 12.4 s side by side in the Timeline view, dashboard 21.4 s. Row counts after: bronze 824, silver 744, daily_orders 12.

**Ep 22.**
- Retry: batch 5 with `fail_first_attempt`; attempt 1 failed in 16.9 s ("Simulated transient error"), 30 s wait, attempt 2 passed in 7.7 s. Retry policy: 1 retry, 30 s, serverless auto-optimization off.
- Run if: six options shown; cleanup set to All done. Forced failure: land_batch failed twice, the rest "Upstream failed", cleanup succeeded.
- If/else `has_new_rows`: `{{tasks.land_batch.values.new_rows}} > 0`. Batch 6: 206 new rows, true branch (2 min 1 s). Same batch again: 0 new rows, false branch to `no_new_data`, pipeline excluded (24 s).
- For each `backfill_batches`: inputs [4,5,6], concurrency 1, nested `backfill_batch` with `batch_id = {{input}}`; iterations 14 s, 7 s, 6 s.

**Ep 23.** Schedule daily 06:00 America/Toronto, cron `0 0 6 * * ?` (shown, not saved). File arrival on `/Volumes/freshcart/raw/landing/orders/`, Test trigger: Success. Uploaded `orders_batch_007.json`; a run "By file arrival" started within about 30 s ("Found 1 new file"). Table update on orders_silver and daily_orders, "Any table is updated", saved Paused (an active one would loop with the pipeline).

**Ep 24.** Job parameter `batch_id` default 8 (the UI warns it overrides the task parameter). Dynamic value menu shown (job.id, job.parameters.batch_id, job.start_time...). Run with batch_id 9: 2 min 0 s, true branch; check_orders printed "land_batch reported 206 new rows in orders_batch_009.json"; bronze 1648, silver 1413, daily_orders 24; dashboard shows the new day.

**Ep 26.** VS Code with the Databricks extension. Deploy button: "Created jobs.freshcart_daily ... 1 created ... Bundle deployed successfully". Run button: `[dev <user>] freshcart_daily_dev` succeeded in 50 s. Changed max_retries 1 to 2 and deployed again: "0 created, 1 changed". In Databricks: "Managed by Declarative Automation Bundles", schedule 06:00 Paused. The retries panel shows "at most 3x" because of serverless auto-optimization. `bundle validate` and deploy from the workspace UI were not recorded.

**Ep 27.** Target switched to prod in the extension: job `freshcart_daily_prod`, schema variable prod. Deploy created it, run succeeded in 60 s. Jobs list: dev "Paused - Schedule", prod "Scheduled". Catalog shows `freshcart.dev.daily_orders` and `freshcart.prod.daily_orders`. The prod schedule was paused afterwards, off camera.

## Edit notes

Blur in every take: the job details side panel (creator and run as), notebook pickers, task Path fields, run details "Run as", the volume owner, the workspace address in run links and the VS Code target picker, and the `.bundle` path in deploy output.
