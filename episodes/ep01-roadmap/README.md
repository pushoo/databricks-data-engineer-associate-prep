# Episode 1: the 2026 roadmap

**Status:** first cut of 0:00 to 3:48 rendered on 27 November 2026 (rows 1 to 39, everything before the labs), on the Mac at Movies/Databricks DE Associate/Ep01/work/Ep01_first_cut_0-3m48.mp4. Still to do: rows 40 to 60, which need the three screen recordings, then music and the outro.

In the first cut, five shots use a designed card where the edit plan calls for a real capture: row 8 (a real job listing), rows 24 and 31 (the exam guide PDF), row 27 (YouTube results) and rows 36 and 39 (the repo, which is still private). Swap in real captures if you want them.

| | |
|---|---|
| Working title | Databricks Data Engineer Associate 2026: The Complete Free Roadmap (Why, Plan, Laptop Lab) |
| Alternative titles | How to Pass the Databricks Data Engineer Associate in 2026 (Free Roadmap + Laptop Lab). The strongest search match, best used once you have passed. / I Sit the Databricks Data Engineer Associate Exam in 11 Weeks. Here Is My Plan |
| Length | The narration runs 6:03. With screen-recording holds, about 7 minutes |
| Covers | Why take the exam, who it is for, the exam in one minute, a five-step plan, and a first run of the laptop lab |
| Lab | Slides and b-roll, then the local lab on your laptop. Free Edition appears for a few seconds only; Episode 2 sets it up |
| Old names to mention | Delta Live Tables, Workflows, Repos |
| Files | [script.md](script.md) for the voice, [edit-plan.md](edit-plan.md) for the edit |

## Why this is Episode 1

The first plan opened with "The 2026 exam explained". The YouTube check in [docs/youtube-research.md](../../docs/youtube-research.md) showed that short roadmap videos with an outcome in the title do far better than plain exam overviews, so the exam facts now take one minute inside a roadmap, and the video ends with something the viewer can run.

## How to produce it

1. Do the checks in the list below.
2. Voice: done. ep01_narration.mp3, with ep01_words.json (word timings) and ep01_rows.csv (line timings), is on the Mac in Movies/Databricks DE Associate/Ep01/voice.
3. Record the three screen recordings (R1 to R3 in the edit plan).
4. Capture the evidence screenshots. The b-roll and logos are downloaded; the list is in edit-plan.md.
5. Edit to the voice, row by row, then re-time the chapters below.

## Before you record

- [ ] **Make the repo public.** The video sends viewers to it three times.
- [ ] Run the local lab once on your own machine. Script 01 and the Delta mode of script 02 have not been run yet (see local-lab/README.md). If the Delta download fails, add --format parquet to script 02.
- [ ] Read the three numbers from your own run of script 02. The script says 618 rows in, 600 out, 18 duplicates, which is what three batches of 200 orders with 6 duplicates each should give. The narration already says these numbers, so a different result means re-voicing line 51.
- [ ] Open the Spark UI from script 03 and find the skewed stage before you record it.
- [ ] Decide on the festival line (row 12): keep it only if you publish before 8 December 2026.
- [ ] Decide on the two third-party captures (rows 8 and 27). The Azure and Databricks logos are approved; Apache Spark and Delta Lake (row 44) are text for now.
- [ ] No token, email address or workspace URL anywhere on screen.

## Facts in the script and where they come from

Check each one again on the day you record. These pages change.

| Line | Claim | Source |
|---|---|---|
| 1, 2, 6 | Databricks passed a $7 billion revenue run-rate, growing more than 80% year over year | Databricks press release, 13 Aug 2026 |
| 2 (chart) | Run-rate of $4.8B in Dec 2025 and $5.4B in Feb 2026 | Databricks press releases of those dates |
| 7 | More than 1,000 customers above $1 million a year | Same press release of 13 Aug 2026 |
| 8 | Job listings name this certificate | Capture a current listing yourself; do not reuse an old one |
| 9 | Microsoft has an Azure Databricks data engineer exam (DP-750) | Microsoft Learn study guide for DP-750 |
| 12 | Learning festival to 8 Dec 2026, four courses, 50% off | The festival page linked in PLAN.md. Re-read its rules |
| 20 to 23 | 45 scored questions, 90 minutes, $200, no prerequisites, multiple choice, valid 2 years | Official exam page and the August 2026 exam guide |
| 24 to 26 | Exam published 4 May 2026; seven sections with weights 21, 22, 16, 15, 10, 10, 6 | August 2026 exam guide |
| 27 | Many of the most-watched courses predate the rebuild | docs/youtube-research.md |
| 28 | The three renames | PLAN.md section 2; confirm each in the docs |
| 32 | The guide recommends five self-paced Academy courses | August 2026 exam guide. Not checked: whether they are free for every account, so the script does not say "free" here |
| 41 | Free Edition has no time limit | PLAN.md section 4. Confirm the wording on the Free Edition docs page |
| 42 | Free Edition is serverless only; no Spark UI there | Free Edition limitations page; PLAN.md section 4 |
| 51 | 618 rows, 600 rows, 18 duplicates | Worked out from the generator code, not from a run |

## YouTube description

    Thinking about the Databricks Certified Data Engineer Associate exam in 2026? This is episode 1 of a free playlist that covers every objective of the current exam (the version published on 4 May 2026).

    In this video: who should take the exam, what is on it, a five-step plan to prepare, and a hands-on lab you can run on your own laptop with open-source Apache Spark and Delta Lake.

    Chapters
    0:00 Is it worth it?
    0:27 Why it matters
    1:14 Who should take it
    1:53 The exam in 60 seconds
    2:49 The five-step plan
    3:48 Two free labs
    4:17 Laptop lab walkthrough
    5:43 Recap and next episode

    Links
    Repo with the plan, tracker and lab scripts: https://github.com/pushoo/databricks-data-engineer-associate-prep
    Official exam page: https://www.databricks.com/learn/certification/data-engineer-associate
    Databricks Free Edition: https://www.databricks.com/learn/free-edition

    I sit this exam in February 2027 and I am studying by teaching. Corrections are welcome in the comments; fixes go in the pinned comment.

    Independent series. Not affiliated with or endorsed by Databricks. No real exam questions are used anywhere in this playlist.
    Recorded: <date>

The chapter times are positions in the narration audio. Replace them after the edit, because the screen recordings push the later chapters back.

## Pinned comment

    Corrections and updates for this video go here. Exam version covered: published 4 May 2026, guide updated 6 August 2026. Tell me your exam date below and I will reply with which episodes to watch first.

## Thumbnail brief

- Headline, two words in a coloured box: 2026 ROADMAP
- Second line, small: FREE LAPTOP LAB
- Episode badge: EP 1, in the same corner on every video in the playlist
- Dark background, one accent colour (purple for Module 0), your face or a laptop on the right
- No Databricks logo larger than a small tile, so the series does not look official

## After publishing

- [ ] Paste the link into episodes/README.md
- [ ] Tick Ep 1 in TRACKER.md
- [ ] Add the video to the playlist as the first item
