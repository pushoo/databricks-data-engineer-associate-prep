# Episode 4: Delta Lake hands-on

▶ **Watch on YouTube:** [Delta Lake Time Travel and RESTORE, Hands-On | Databricks DE Associate 2027 (Ep 4)](https://youtu.be/LFBmRHdOwkI) (premieres Jan 4, 2027, 9:00 AM ET) · [Full playlist](https://www.youtube.com/playlist?list=PLNtcTC1lznQA)

📖 **Read the article:** [Medium write-up with diagrams](https://medium.com/p/79e69e1527d4) (publishes Dec 1, 2026)

**Status (28 November 2026):** script, edit plan, narration and a first cut with no placeholders. Still to do: accent check, practice pauses, music and the outro.

| | |
|---|---|
| Working title | Delta Lake Hands-On: History, Time Travel and RESTORE \| Data Engineer Associate 2026 (Ep 4) |
| Exam section | 1. Databricks Intelligence Platform (6%) |
| Objective | Core components of the platform: Delta Lake |
| Lab | SQL statements with real results from open-source Delta Lake. The same statements work in the Databricks SQL editor |
| Length | Narration 3:14 |
| Files | [script.md](script.md), [edit-plan.md](edit-plan.md), and [local-lab/01_delta_basics.py](../../local-lab/01_delta_basics.py) for a script version of the same demo |

## Opening question

Someone ran a DELETE on a Delta table and removed the wrong rows. Which command brings the table back? Answer: RESTORE TABLE ... TO VERSION AS OF.

## Facts in the script and where they come from

| Lines | Claim | Source |
|---|---|---|
| 9 | Delta is the default table format on Databricks, so USING DELTA is optional there | "What is Delta Lake in Databricks?" in the docs |
| 10 to 28 | Every statement and result | A real run on 28 November 2026, open-source Delta Lake 4.4.1 |
| 18 | An INSERT appears in the history as WRITE | The same run. Check the name in a Databricks workspace before recording there |
| 22 | TIMESTAMP AS OF works like VERSION AS OF | Delta Lake time travel docs. Not run |
| 27 | One JSON file per version in _delta_log | The same run: files 0 to 4, plus checksum and checkpoint files |
| 31 | VACUUM removes old data files and limits time travel; UNDROP is for dropped tables | From the Databricks docs for VACUUM and UNDROP. Not re-read on 28 November: check both before publishing |

## Before publishing

- [ ] Listen for the accent
- [ ] Re-read the VACUUM and UNDROP docs (line 31)
- [ ] Description: objective, chapter times, repo link, playlist link, recording date
- [ ] Paste the link into episodes/README.md and tick TRACKER.md
