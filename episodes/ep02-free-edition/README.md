# Episode 2: Free Edition and FreshCart

▶ **Watch on YouTube:** [Databricks Free Edition Setup + Your First Project | Data Engineer Associate 2027 (Ep 2)](https://youtu.be/_2Kvl-q04Oc) (premieres Jan 2, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/92849cd50cdf) (publishes Nov 30, 2026)

**Status (27 November 2026):** script, edit plan and narration are done, and a first cut is rendered with a labelled placeholder wherever a screen recording goes. Still to do: the three screen recordings, two evidence screenshots, music and the outro.

| | |
|---|---|
| Working title | Databricks Free Edition Setup and Your First Volume | Data Engineer Associate 2026 (Ep 2) |
| Exam section | 1. Databricks Intelligence Platform (6%) |
| Objective | Core components of the platform: workspace, compute and Unity Catalog objects |
| Lab | Free Edition |
| Length | Narration 4:21; about 6 minutes with the recordings |
| Files | [script.md](script.md), [edit-plan.md](edit-plan.md) |

## Opening question

A team receives raw JSON and CSV files every hour. The files must be governed by Unity Catalog before anything loads them into tables. Where should they land? Answer: a volume.

## Facts in the script and where they come from

| Lines | Claim | Source |
|---|---|---|
| 9, 10 | Free Edition is a no-cost version for students, educators and hobbyists; it replaced Community Edition | Free Edition page in the Databricks docs |
| 11, 12, 14 | Serverless only; one SQL warehouse at the smallest size; over quota, compute stops for the rest of the day and data stays; not for commercial use | Free Edition limitations page |
| 15 | Sign-in by email, Google or Microsoft | Free Edition limitations page |
| 19 to 21, 25 | Volumes govern non-tabular data; tables are for tabular data; paths start with /Volumes/catalog/schema/volume | Volumes page in the Databricks docs |
| 23, 24 | The three CREATE statements, and the fallback to the default catalog | project/README.md. Not yet run in a real workspace |
| 29 to 31 | Three folders; 206 lines for 200 orders; nested items; messy emails; customer 1 has about 40% of orders | project/generate_freshcart.py |

## Before publishing

- [ ] Sign up for Free Edition and run the whole demo once before recording
- [ ] Record R1 to R3 (listed in edit-plan.md) and put them in Movies/Databricks DE Associate/Ep02/footage
- [ ] No token, email address or workspace URL visible
- [ ] Description: objective, chapter times, repo link, playlist link, recording date
- [ ] Paste the link into episodes/README.md and tick TRACKER.md
