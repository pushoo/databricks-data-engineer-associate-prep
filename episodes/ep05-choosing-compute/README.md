# Episode 5: choosing compute

▶ **Watch on YouTube:** [Databricks Compute: Serverless vs All-Purpose vs Jobs vs SQL Warehouse | DE Associate 2027 (Ep 5)](https://youtu.be/fuVWU0xvdVU) (premieres Jan 5, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/27513f33ffe6) (publishes Dec 2, 2026)

**Status (28 November 2026):** script, edit plan, narration and a first cut. One 6-second shot (row 29) is a placeholder for a Free Edition screen recording. Still to do: that recording, accent check, pauses, music and the outro.

| | |
|---|---|
| Working title | Databricks Compute Explained: Serverless vs All-Purpose vs Jobs vs SQL Warehouse \| Data Engineer Associate 2026 (Ep 5) |
| Exam section | 1. Databricks Intelligence Platform (6%) |
| Objective | Compute services: characteristics, limitations and cost models, and choosing the right one for a workload |
| Lab | Slides, with one short look at Free Edition |
| Length | Narration 3:33 |
| Files | [script.md](script.md), [edit-plan.md](edit-plan.md) |

## Opening question

A team runs a Python notebook as a scheduled job every night. It needs no special cluster settings. Which compute should run it? Answer: serverless compute for jobs.

## Facts in the script and where they come from

Read on 28 November 2026 unless a row says otherwise. Check each one again on the day you record.

| Lines | Claim | Source |
|---|---|---|
| 6 | Objective 2 of section 1 | Exam guide, August 2026 |
| 9, 10 | Serverless: Databricks manages the settings; faster start-up and automatic scaling; recommended for most workloads | "Compute selection recommendations" and "Configure compute for jobs" in the docs |
| 11 | All-purpose compute: provisioned compute used to analyze data in notebooks; you create, terminate and restart it | "Compute" in the docs |
| 12, 13 | Jobs compute is created by the job scheduler, terminates when the job is complete and cannot be restarted | "Compute" in the docs |
| 14, 15 | SQL warehouses run SQL; three types, serverless, pro and classic; serverless is recommended | "SQL warehouse types" and "Compute selection recommendations" |
| 17 to 20 | DBUs; an all-purpose cluster bills while it is on; jobs compute is priced lower than all-purpose | General knowledge and the Databricks pricing page. NOT re-read on 28 November: check the pricing page before publishing |
| 23 | SQL warehouse for SQL analytics and dashboards | "Compute selection recommendations" |
| 25 | Classic jobs compute for non-SQL jobs that need custom cluster settings not available in serverless | Same page |
| 27 | Classic all-purpose compute when you need the RDD API or R | Same page |
| 28 to 30 | Free Edition: serverless compute only, one SQL warehouse at the smallest size | Free Edition limitations page |
| 33 | All-purpose compute is not optimized for automated workloads; avoid it for jobs | "Compute selection recommendations" and "Configure compute for jobs" |

## Before publishing

- [ ] Check lines 17 to 20 against the pricing page
- [ ] Record R1 in Free Edition
- [ ] Listen for the accent
- [ ] No token, email address or workspace URL visible
- [ ] Paste the link into episodes/README.md and tick TRACKER.md
