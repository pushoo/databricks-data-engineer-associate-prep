# Episode 3: platform architecture

▶ **Watch on YouTube:** [Databricks Architecture Explained: Lakehouse, Delta Lake, Unity Catalog | DE Associate 2027 (Ep 3)](https://youtu.be/3gFRnyRAeZo) (premieres Jan 3, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/ddd07ff079e7) (publishes Dec 1, 2026)

**Status (28 November 2026):** script, edit plan and narration are done, and a first cut is rendered with a labelled placeholder where the Catalog Explorer recording goes. Still to do: the two screen recordings, two evidence screenshots, the practice pauses, music and the outro. The demo has not been run in a real workspace.

| | |
|---|---|
| Working title | Databricks Architecture in One Diagram: Lakehouse, Delta Lake, Unity Catalog \| Data Engineer Associate 2026 (Ep 3) |
| Exam section | 1. Databricks Intelligence Platform (6%) |
| Objective | Understand the core components of the Databricks Platform, such as its architecture, Delta Lake, and Unity Catalog |
| Lab | Slides, then Free Edition for a short Catalog Explorer demo |
| Length | Narration 4:06; about 5 minutes with the demo |
| Files | [script.md](script.md), [edit-plan.md](edit-plan.md) |

## Opening question

A data engineer runs a notebook on serverless compute. Where does that compute run? Answer: in the serverless compute plane, inside the Databricks account.

## Facts in the script and where they come from

Read on 28 November 2026. Check each one again on the day you record.

| Lines | Claim | Source |
|---|---|---|
| 6, 7 | Objective 1 of section 1; section 1 is 6% | Exam guide, August 2026 |
| 8 to 10 | What a lakehouse combines | Plain-language summary, not a quote. Compare it with "What is a data lakehouse?" in the docs before recording |
| 12 to 16 | Control plane and compute plane; the web application is in the control plane; serverless compute runs in a serverless compute plane in your Databricks account; classic compute runs in your cloud account | "High-level architecture" in the Databricks docs |
| 17 | Free Edition is serverless only | Free Edition limitations page |
| 19, 20 | Delta Lake extends Parquet data files with a file-based transaction log for ACID transactions | "What is Delta Lake in Databricks?" in the docs |
| 21 | Delta Lake is the default format; all tables are Delta tables unless otherwise specified | Same page |
| 24 | One place to manage permissions for tables, files and models | "What is Unity Catalog?" in the docs |
| 25 to 27 | Metastore at the top; three-level namespace catalog.schema.object; tables, views, volumes, functions and models | Same page, and "Unity Catalog securable objects" |
| 29, 30 | Databricks recommends managed tables for most workloads; for external tables Unity Catalog manages access but does not control the underlying files | "Database objects in Databricks" in the docs |
| 33 | Privileges granted on a catalog apply to everything inside it | "Unity Catalog securable objects" in the docs |
| 31 to 34 | The Catalog Explorer steps and the USE statements | Not yet run in a real workspace. Free Edition may show different tabs |

## Before recording

- [ ] Run the demo once in Free Edition and correct rows 31 to 34 if the screens differ
- [ ] Capture E1 and E2 (listed in edit-plan.md)
- [x] Voice: recorded, 3,990 ElevenLabs credits
- [ ] Listen for the accent
- [ ] No token, email address or workspace URL visible

## After publishing

- [ ] Paste the link into episodes/README.md and tick TRACKER.md
