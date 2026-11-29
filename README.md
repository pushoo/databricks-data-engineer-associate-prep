# Databricks Data Engineer Associate: learn it by teaching it

Companion repo for a YouTube playlist that covers every objective of the **Databricks Certified Data Engineer Associate** exam (May 2026 version, exam guide updated August 2026). Each video is built hands-on, so making the playlist is also the study plan.

> Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions appear here; every practice question is original.

## Start here

| File | What it is |
|---|---|
| [PLAN.md](PLAN.md) | The full plan: exam facts, lab setup, the 46-video playlist, how to make each video, schedule, sources |
| [TRACKER.md](TRACKER.md) | Week-by-week checklist. Tick boxes as you go |
| [docs/episode-template.md](docs/episode-template.md) | One-page outline to fill in before recording |
| [docs/exam-traps.md](docs/exam-traps.md) | Running revision sheet of facts the exam likes to test |
| [docs/video-style.md](docs/video-style.md) | How every video is edited: the visual kit, colours, b-roll rules |
| [docs/youtube-research.md](docs/youtube-research.md) | Which exam-prep videos get views, and what that changed in the plan |
| [docs/ep11-20-research.md](docs/ep11-20-research.md) | YouTube research and the plan for Episodes 11 to 20 |
| [docs/ep21-30-research.md](docs/ep21-30-research.md) | Research and plan for Episodes 21 to 30: Lakeflow Jobs, CI/CD, monitoring |
| [docs/viewer-review-ep01-10.md](docs/viewer-review-ep01-10.md) | A viewer's review of Episodes 1 to 10, and what changed |
| [docs/youtube-metadata.md](docs/youtube-metadata.md) | Titles, descriptions with chapters, and tags for Episodes 1 to 10 |
| [docs/youtube-metadata-11-20.md](docs/youtube-metadata-11-20.md) | Titles, descriptions with chapters, and tags for Episodes 11 to 20 |
| [episodes/ep01-roadmap](episodes/ep01-roadmap/README.md) | Episode 1: narration script and shot-by-shot edit plan |

## The exam in brief

- 45 scored multiple-choice questions in 90 minutes. No lab, no coding task.
- $200 USD, online from home or at a test center, valid for two years.
- Seven sections: Platform 6%, Ingestion 21%, Transformation 22%, Lakeflow Jobs 16%, CI/CD 10%, Troubleshooting 10%, Governance 15%.

## Two labs

| Lab | Use it for | Setup |
|---|---|---|
| **Databricks Free Edition** (main lab) | Everything Databricks-specific: Auto Loader, COPY INTO, Lakeflow Jobs and pipelines, Unity Catalog, bundles | Sign up at databricks.com/learn/free-edition |
| **Local open-source Spark** (second lab) | What Free Edition can't show (Spark UI, most Spark settings) and quota-free syntax practice | [local-lab/README.md](local-lab/README.md) |

Databricks itself cannot be installed locally. The local lab runs the open-source engines underneath it: Apache Spark and Delta Lake.

## Quick start

```bash
git clone https://github.com/pushoo/databricks-data-engineer-associate-prep.git
cd databricks-data-engineer-associate-prep

# 1. Generate the FreshCart practice data (plain Python, no installs)
python project/generate_freshcart.py --out data/raw --batch 1
python project/generate_freshcart.py --out data/raw --batch 2
python project/generate_freshcart.py --out data/raw --batch 3

# 2. Set up the local lab (needs Java 17 or later)
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r local-lab/requirements.txt

# 3. Run the labs
python local-lab/01_delta_basics.py
python local-lab/02_freshcart_medallion.py --raw data/raw
python local-lab/03_spark_ui_skew.py
python local-lab/04_spark_settings.py
```

## What's in the repo

```
PLAN.md                 the playlist and study plan
TRACKER.md              week-by-week checklist
docs/                   episode template, exam-traps sheet, video style, YouTube research
project/                FreshCart: the one project used in every episode
local-lab/              open-source Spark + Delta scripts for your laptop
practice-questions/     starter bank of original questions, 5 per exam section
episodes/               index of all 46 videos; one folder per finished video (Ep 1 to 20 so far)
```

## The playlist

46 videos: 39 teaching episodes (Ep 1 to 39) and 7 practice-question videos (P1 to P7, one per exam section). The full list with what to show on screen is in [PLAN.md](PLAN.md#6-the-playlist).

| Module | Videos |
|---|---|
| 0. Start here | Ep 1-2 |
| 1. Databricks Intelligence Platform | Ep 3-5, P1 |
| 2. Data Ingestion and Loading | Ep 6-12, P2 |
| 3. Data Transformation and Modeling | Ep 13-20, P3 |
| 4. Working with Lakeflow Jobs | Ep 21-24, P4 |
| 5. Implementing CI/CD | Ep 25-28, P5 |
| 6. Troubleshooting, Monitoring and Optimization | Ep 29-32, P6 |
| 7. Governance and Security | Ep 33-36, P7 |
| 8. Exam readiness | Ep 37-39 |
