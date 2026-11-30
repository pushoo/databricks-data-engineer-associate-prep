# Databricks Data Engineer Associate: learn it by teaching it

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

A plan for a YouTube playlist that covers every objective of the current exam, built so that making each video is also how you study for it.

Researched 21 November 2026 against the official exam page, the August 2026 exam guide, the certification FAQ and the Databricks docs. Updated 27 November 2026: Episode 1 was re-planned after a check of which exam-prep videos get views ([docs/youtube-research.md](docs/youtube-research.md)), and the edit style for every video is now set out in [docs/video-style.md](docs/video-style.md). Links are in [Sources](#sources). Re-read the exam guide two weeks before your exam date; Databricks itself advises this because the guide changes.

One caveat up front: no playlist can guarantee a pass. What this plan does guarantee is coverage. Every objective in the exam guide maps to at least one episode with a hands-on lab, the episode count per section follows the exam weights, and every section ends with a practice-question video.

---

## 1. Do this before 8 December (it can halve the exam fee)

Databricks is running an **Advanced Learning Festival from 10 November to 8 December 2026**. If you finish all four courses in the Associate Data Engineering pathway inside that window, you get **50% off any certification** (worth $100 on this exam) plus 20% off an Academy Labs subscription. Vouchers are emailed on 14 December 2026.

The four courses are the same ones the exam guide recommends, so this is study time, not a detour:

1. Data Ingestion with Lakeflow Connect
2. Deploy Workloads with Lakeflow Jobs
3. Build Data Pipelines with Lakeflow Spark Declarative Pipelines
4. DevOps Essentials for Data Engineering

Rules that trip people up:

- Complete every component of each course, including the introduction sections.
- Use the same email for Customer Academy and for Webassessor (the exam platform). The voucher is tied to that email.
- Commenters on the event page say a course must be both started and finished inside the window. That is unofficial, so start fresh inside the window to be safe.
- The event page does not state when the voucher expires. Vouchers from the previous festival lasted about 90 days. Check the date in your voucher email before you plan the exam.

Enroll at customer-academy.databricks.com using the links on the event page.

---

## 2. The exam in one table

| Item | Detail |
|---|---|
| Questions | 45 scored multiple choice, plus up to 10 unscored ones that are not marked |
| Time | 90 minutes (about 2 minutes per scored question) |
| Fee | $200 USD plus tax |
| Delivery | Online proctored at home, or at a test center (Kryterion / Webassessor) |
| Aids | None allowed |
| Code | SQL where possible, otherwise Python |
| Passing score | Not published |
| Validity | 2 years |
| Retake | 14-day wait, full fee each time, no limit on attempts |
| Exam version | Published 4 May 2026; guide last updated 6 August 2026 |

### Section weights

| # | Section | Weight | Teaching episodes | Practice-question videos |
|---|---|---|---|---|
| 1 | Databricks Intelligence Platform | 6% | 3 | 1 |
| 2 | Data Ingestion and Loading | 21% | 7 | 1 |
| 3 | Data Transformation and Modeling | 22% | 8 | 1 |
| 4 | Working with Lakeflow Jobs | 16% | 4 | 1 |
| 5 | Implementing CI/CD | 10% | 4 | 1 |
| 6 | Troubleshooting, Monitoring and Optimization | 10% | 4 | 1 |
| 7 | Governance and Security | 15% | 4 | 1 |
| | Intro and exam readiness | | 5 | (includes the mock exam) |
| | **Total: 46 videos** | | **39** | **7** |

The exam is multiple choice only. There is no lab or coding task. The hands-on episodes exist because the questions are scenario-based, and the practice-question videos exist because answering in exam format is its own skill.

### Old names you will see in older videos

The May 2026 exam was rebuilt from five sections to seven, and most older prep content is out of date. Say both names on camera the first time, because viewers search for the old ones.

| Old name | Current name |
|---|---|
| Delta Live Tables (DLT) | Lakeflow Spark Declarative Pipelines |
| Workflows / Jobs | Lakeflow Jobs |
| Repos | Git folders |
| Databricks Asset Bundles | Declarative Automation Bundles (renamed 16 March 2026; still "DABs", same CLI commands) |
| Community Edition | Free Edition (Community Edition was retired in 2025) |

New or expanded in 2026: a dedicated CI/CD section, a dedicated troubleshooting section, Lakeflow Connect, COPY INTO, Spark tuning parameters, gold-layer object types, column masks, row filters, ABAC policies, DENY, service principals. Dropped or de-emphasized: Delta Sharing, Lakehouse Federation, Databricks Connect.

---

## 3. The method: one loop per episode

Each episode is one pass through this loop. You learn the topic in steps 1 to 3; recording it in step 5 is what makes it stick.

1. **Read** the objective in the exam guide, then the matching Academy lesson and docs page. (30 to 45 min)
2. **Build** the lab in Free Edition until it works.
3. **Rebuild it from a blank notebook without notes.** If you can't, you don't know it yet, and you're not ready to record.
4. **Outline** on one page: the exam question you open with, the single diagram, the demo steps, the exam points, three practice questions.
5. **Record** screen and voice in one or two takes.
6. **Edit** out waiting time and mistakes that don't teach anything.
7. **Publish**, add to the playlist, push the notebook to GitHub.
8. **Log** anything a viewer corrects. Wrong answers you fix in public are the ones you remember in the exam.

Keep a running "exam traps" note as you go. It becomes your revision sheet and the script for the final episodes.

---

## 4. Lab setup: Databricks Free Edition

Free Edition costs nothing and has no time limit, which makes it the right place to record. It is serverless-only and quota-limited, so some exam topics cannot be shown live. Plan for that now instead of discovering it mid-recording.

### What works

| Feature | Free Edition limit |
|---|---|
| Notebooks (Python and SQL) | Serverless, limited size and usage |
| SQL warehouse | One, 2X-Small |
| Lakeflow Jobs | Up to 5 concurrent tasks |
| Lakeflow pipelines | One active pipeline per pipeline type |
| Unity Catalog | One workspace, one metastore |
| Sample data | `samples` catalog (`nyctaxi`, `tpch`, `tpcds_sf1`, `wanderbricks`) and file datasets under `/Volumes/samples/databricks/datasets/` |

If you exceed the daily quota, compute shuts off for the rest of the day (the rest of the month in extreme cases). Your data stays. Record in short sessions and never leave a streaming query running.

### What does not work, and what to record instead

| Exam topic | Why it's blocked | What to do on camera |
|---|---|---|
| All-purpose clusters, job clusters, cluster config | No classic compute | Explain with a diagram and the docs page; show serverless and the SQL warehouse live |
| Spark UI (skew, shuffle, spill) | Not available on serverless; the query profile replaces it | Run open-source PySpark on your laptop (`pip install pyspark`) and open the Spark UI at `localhost:4040`. Also show the query profile in Free Edition |
| Executor/driver memory and most Spark settings | Serverless only allows a short list of settings (`spark.sql.shuffle.partitions` is on it) | Set shuffle partitions live in Free Edition; show the rest in local PySpark |
| Lakeflow Connect database connectors using CDC | The ingestion gateway needs classic compute | Explain the gateway + pipeline architecture with a diagram; walk through the setup screens in the docs |
| External tables and external locations | No custom storage locations | Demo managed tables live; explain external tables and the convert commands from the docs |
| Cluster startup failures, out-of-memory errors | No classic compute | Scenario walkthrough: symptom, cause, fix |
| Streaming with time-based triggers | Serverless supports `Trigger.AvailableNow` only | Use `availableNow`, and say why |
| Scala and R | Not supported | Not on the exam; skip |
| Calls to arbitrary websites | Outbound internet limited to trusted domains | Test your REST example first; if blocked, walk through the code |

A 14-day free trial exists (up to $400 in credits), but the express-setup trial also gives a serverless workspace, and the cloud-account trial incurs charges from your cloud provider. For this exam, local PySpark plus diagrams is enough.

### Second lab: open-source Spark and Delta on your laptop

Databricks itself is proprietary and cannot be installed locally. The engines underneath it are open source and can. Use them as a supplement to Free Edition, never as a replacement: Auto Loader, COPY INTO, Lakeflow Jobs, Lakeflow Connect, bundle deployment, predictive optimization and Databricks' row filters, column masks and ABAC do not exist in the open-source stack.

| Open-source project | What it adds to your study | Used in |
|---|---|---|
| Apache Spark (PySpark) | The Spark UI at `localhost:4040`, every Spark setting, unlimited practice with no quota | Ep 13-16, 20, 30 |
| Delta Lake (`delta-spark`) | Delta tables, history, time travel, restore | Ep 4 |
| Spark Declarative Pipelines (in Apache Spark 4.1 and later) | The open-source form of Lakeflow pipelines, run with the `spark-pipelines` command | Ep 17 (optional) |
| Unity Catalog open source | A local catalog server with the three-level namespace | Ep 3 (optional) |

Setup takes five minutes: install Java 17 or later, then `pip install pyspark delta-spark`. The companion repo has a `local-lab/` folder with scripts for Delta basics, a FreshCart bronze-silver-gold run, a skewed join to inspect in the Spark UI, and a Spark settings experiment.

When to reach for which lab:

| You want to... | Use |
|---|---|
| Show anything with "Lakeflow", "Auto Loader", "Unity Catalog" or "bundle" in its name | Free Edition |
| Show the Spark UI, executor or driver memory, or the broadcast threshold | Local |
| Drill PySpark and SQL syntax without spending daily quota | Local |
| Record the final demo for an episode | Free Edition, unless the row above says local |

Community projects such as `sbischoff-ai/localbricks` wrap these pieces in a Databricks-like notebook environment. They are untested here; treat them as optional extras.

### Check these in your own workspace before you script the episode

The docs do not confirm these for Free Edition. Each takes five minutes to test.

- File-arrival trigger on a Unity Catalog managed volume (Ep 23)
- Creating groups and service principals without the account console (Ep 34)
- Row filters, column masks and ABAC policies (Ep 35, 36)
- Databricks CLI login and `bundle deploy`. Community posts report it works with `databricks auth login` or a personal access token (Ep 26)
- Connecting a Git folder to GitHub (Ep 25)

---

## 5. One project for the whole playlist

Use one small, invented business from episode 2 to episode 36, so each video adds a layer to something viewers already understand. Suggested: **"FreshCart", a fictional online grocery store.**

Write one generator notebook that drops files into a Unity Catalog volume on demand:

| File | Format | Built-in problems (on purpose) |
|---|---|---|
| `orders` | JSON, with a nested `items` array | Duplicates, late files, a new column appears in a later batch |
| `customers` | CSV | Nulls, mixed-case emails, dates stored as text |
| `products` | CSV | Clean; small enough to broadcast |

Why generate data instead of using the samples: you control when new files arrive (Auto Loader, COPY INTO, file-arrival triggers), you can add a new column on cue (schema evolution), and you can make one customer own most of the orders (data skew).

The finished project:

```
generator notebook -> volume (raw files)
   -> bronze (Auto Loader / COPY INTO)
   -> silver (cleaned, deduplicated, quality rules)
   -> gold (materialized views, streaming tables)
orchestrated by a Lakeflow Job with triggers
deployed as a bundle from GitHub
secured with grants, a row filter and a column mask
```

Keep everything in one GitHub repo with a folder per episode, and make it public when the first video goes out. The repo is the lab for episodes 25 to 28, and it gives viewers something to copy.

---

## 6. The playlist

Target 10 to 15 minutes per episode; Episode 1 is a faster roadmap video of about 8 minutes. Each module ends with a practice-question video (P1 to P7) that keeps its own numbering, so the episode numbers stay stable. "Lab" says where you record: **FE** = Free Edition, **Local** = PySpark on your laptop, **Slides** = diagram and docs walkthrough.

### Module 0: Start here

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 1 | The 2026 roadmap: why take the exam, who it is for, the exam in one minute, a five-step plan, and a first run of the laptop lab | Scripted line by line and edited in the fast style: evidence screenshots, b-roll, the weights chart, then the local lab running FreshCart. Script and edit plan: [episodes/ep01-roadmap](episodes/ep01-roadmap/README.md) | Slides + Local |
| 2 | Two labs and the FreshCart project | Free Edition sign-up and tour; catalog, schema and volume; run the data generator in a notebook; recap the local lab from Episode 1 in one minute and say what each lab is for; the old and new product names | FE + Local |

### Module 1: Databricks Intelligence Platform (6%)

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 3 | Platform architecture: lakehouse, Delta Lake and Unity Catalog | One architecture diagram; the three-level namespace `catalog.schema.table`; Catalog Explorer | FE + Slides |
| 4 | Delta Lake hands-on | Create a table, update it, `DESCRIBE HISTORY`, time travel, `RESTORE TABLE ... TO VERSION AS OF` | FE |
| 5 | Choosing compute: serverless, all-purpose, job clusters, SQL warehouses | Comparison table with cost model per type; three "which compute?" scenarios | FE + Slides |
| P1 | Practice questions: Platform | 10 original exam-style questions; pause, answer, then why each wrong option is wrong | Slides |

Exam points to say out loud:

- Delta adds a transaction log on top of Parquet files; that log is what makes ACID, history and time travel possible.
- Job clusters for scheduled production work, all-purpose for interactive development, SQL warehouses for many concurrent SQL users. One of the official sample questions is exactly this choice.

### Module 2: Data Ingestion and Loading (21%)

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 6 | Ingestion patterns: batch, streaming, incremental | Upload a local file to a volume, create a table from it; draw the three patterns | FE |
| 7 | COPY INTO | Load CSVs from the volume, run it twice, show nothing reloads | FE |
| 8 | Auto Loader basics | `cloudFiles` source, schema location, checkpoint, `availableNow`; drop new files and rerun | FE |
| 9 | Auto Loader schema enforcement and evolution | Generator adds a column; show each schema evolution mode and the rescued data column | FE |
| 10 | JSON and nested data into Delta | Read nested orders, access fields, parse JSON strings, flatten the `items` array | FE |
| 11 | Lakeflow Connect: standard vs managed connectors | Connector types, connection + gateway + ingestion pipeline diagram, setup walkthrough | Slides (+FE for file upload) |
| 12 | JDBC, ODBC and REST ingestion, and choosing the right tool | Notebook that pulls from an API and lands a table; the decision table below | FE or code walkthrough |
| P2 | Practice questions: Ingestion and Loading | 10 original exam-style questions; pause, answer, then why each wrong option is wrong | Slides |

Decision table for Ep 12 (verify each row against the docs as you script it):

| Situation | Tool |
|---|---|
| Files keep landing in cloud storage, large volume, schema may change | Auto Loader |
| Occasional file loads with plain SQL, modest file counts | COPY INTO |
| SaaS app or database with a managed connector (Salesforce, SQL Server, ServiceNow, Google Analytics...) | Lakeflow Connect managed connector |
| Source with no connector, custom API | Notebook with JDBC/REST, scheduled by a Lakeflow Job |

Exam points to say out loud:

- COPY INTO and Auto Loader both skip files they have already loaded. Know how each one remembers (COPY INTO tracks loaded files on the table; Auto Loader uses a checkpoint).
- Schema enforcement rejects mismatched data; schema evolution adapts the table. Know what happens to the stream when a new column appears in the default mode.
- Managed connectors are configured, not coded; standard connectors (Auto Loader, COPY INTO, streaming sources) are customizable.

### Module 3: Data Transformation and Modeling (22%)

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 13 | Bronze to silver: cleaning data | Handle nulls, cast types, standardize text; PySpark and SQL side by side | FE |
| 14 | Columns, rows and arrays | Add, drop, rename, split, filter, `explode` | FE |
| 15 | Joins and unions | Inner, left, multi-key, cross, broadcast hint; `UNION` vs `UNION ALL`; union by name | FE |
| 16 | Deduplication and aggregation | `dropDuplicates`, window-based dedup, `count`, `approx_count_distinct`, summary statistics | FE |
| 17 | Lakeflow Spark Declarative Pipelines | Build bronze-silver-gold as a pipeline in SQL, then Python; read the pipeline graph | FE |
| 18 | Gold layer: view vs materialized view vs streaming table vs table | Create one of each on the same data; compare cost, freshness and refresh behaviour | FE |
| 19 | Data quality checks | Pipeline expectations (warn, drop, fail); table constraints (`NOT NULL`, `CHECK`) | FE |
| 20 | Spark tuning parameters | Shuffle partitions, default parallelism, executor/driver memory, auto-broadcast threshold, AQE; change one, measure again | FE + Local |
| P3 | Practice questions: Transformation and Modeling | 10 original exam-style questions; pause, answer, then why each wrong option is wrong | Slides |

Exam points to say out loud:

- `UNION` removes duplicates, `UNION ALL` keeps them. PySpark `union` matches columns by position, not name.
- Broadcast joins send the small table to every executor and avoid a shuffle.
- A view runs its query every time; a materialized view stores results and refreshes; a streaming table processes each new row once, append-style.
- The three expectation behaviours: keep the row and record the violation, drop the row, or fail the update.

### Module 4: Working with Lakeflow Jobs (16%)

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 21 | Your first job: tasks and the DAG | Notebook, SQL query, pipeline and dashboard tasks with dependencies | FE |
| 22 | Control flow | Retries, timeouts, if/else condition task, "run if" rules, for-each loop | FE |
| 23 | Triggers | Scheduled, file arrival, table update; when time-based vs data-driven is the right choice | FE |
| 24 | Orchestrating FreshCart end to end | Parameters and values passed between tasks; full job from generator to gold | FE |
| P4 | Practice questions: Lakeflow Jobs | 10 original exam-style questions; pause, answer, then why each wrong option is wrong | Slides |

Exam points to say out loud:

- File-arrival and table-update triggers run when data is ready; a schedule runs whether or not data is ready. Two of the ten official sample-question topics come from this module (task timeouts, trigger choice for file ingestion).
- Know which task types exist and that dependencies form a directed acyclic graph.

### Module 5: Implementing CI/CD (10%)

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 25 | Git folders | Connect GitHub, create a branch, commit, push, open a pull request | FE + GitHub |
| 26 | Declarative Automation Bundles, part 1 | Install the CLI, `bundle init`, read `databricks.yml`, `validate`, `deploy`, `run` | FE + terminal |
| 27 | DABs part 2: one codebase for dev, test and prod | Targets, variables, overrides; deploy the same bundle to a dev and a prod schema | FE + terminal |
| 28 | Automated CI/CD | GitHub Actions workflow that validates on pull request and deploys on merge; keeping secrets out of the repo | GitHub |
| P5 | Practice questions: CI/CD | 10 original exam-style questions; pause, answer, then why each wrong option is wrong | Slides |

Exam points to say out loud:

- Git folders are for version control and collaboration; bundles are for packaging and deploying jobs, pipelines and other resources. They work together.
- The order is validate, deploy, run. Targets hold what differs per environment.
- Secrets go in the CI system's secret store or a secret scope, never in `databricks.yml`. An official sample question covers this.
- Free Edition has one workspace, so simulate environments with separate schemas and say so on camera.

### Module 6: Troubleshooting, Monitoring and Optimization (10%)

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 29 | Monitoring jobs and pipelines | Run history, comparing a run with its baseline, task graph, failure rates, repairing a failed run | FE |
| 30 | Reading the Spark UI: skew, shuffle, spill | Skewed FreshCart join on local PySpark; stage metrics; then the query profile on serverless | Local + FE |
| 31 | Liquid Clustering and predictive optimization | `CLUSTER BY` on a table, `OPTIMIZE`, automatic clustering; how this replaces partitioning and Z-order | FE |
| 32 | Debugging failures | Three scenarios: cluster won't start, library conflict, out of memory. Symptom, cause, fix | Slides |
| P6 | Practice questions: Troubleshooting, Monitoring and Optimization | 10 original exam-style questions; pause, answer, then why each wrong option is wrong | Slides |

Exam points to say out loud:

- Skew shows up as a few tasks in a stage taking far longer and reading far more data than the median. This is an official sample-question topic.
- Spill means data did not fit in memory and went to disk.
- Predictive optimization runs maintenance on Unity Catalog managed tables for you.

### Module 7: Governance and Security (15%)

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 33 | Managed vs external tables | Create, alter, drop; what happens to the data files in each case; converting between them | FE + Slides |
| 34 | GRANT, REVOKE, DENY | Privileges on catalog, schema and table; inheritance; users, groups and service principals | FE |
| 35 | Row filters and column masks | Mask an email column by group; filter rows by region | FE |
| 36 | ABAC policies | Tag columns, write one policy that masks every tagged column across the catalog | FE or Slides |
| P7 | Practice questions: Governance and Security | 10 original exam-style questions; pause, answer, then why each wrong option is wrong | Slides |

Exam points to say out loud:

- Dropping a managed table removes the data; dropping an external table removes only the metadata.
- To query a table a user needs the table privilege plus `USE CATALOG` and `USE SCHEMA` on its parents.
- Grant to groups, not individuals. Service principals are identities for automation.
- Row filters and column masks are set per table; ABAC policies apply the same logic centrally through tags. Column masking by group and reverting a managed/external conversion are both official sample-question topics.

### Module 8: Exam readiness

| Ep | Video | On screen | Lab |
|---|---|---|---|
| 37 | The 10 official sample-question topics, explained | The topic behind each sample question and why the right answer is right, with your own practice questions | Slides |
| 38 | Full mock exam and strategy | 45 original questions weighted like the real exam, a 90-minute timing plan, how to eliminate options | Slides |
| 39 | Exam day at home: setup, check-in, result | System check, room and ID, what the process felt like (never the questions) | Camera |

---

## 7. How to make each video

### Episode template

| Time | Segment | Purpose |
|---|---|---|
| 0:00 | An exam-style question on today's topic | Hook; viewers stay to learn the answer |
| 0:30 | "This is objective X of section Y, worth Z%" | Tells viewers why it matters |
| 1:00 | The concept with one diagram | No more than three minutes of slides |
| 4:00 | Hands-on demo in the FreshCart project | The core of the video |
| 11:00 | Exam points and common wrong answers | The part people rewatch before the exam |
| 13:00 | Three practice questions, pause, then answers | Active recall |
| 14:30 | Recap in one sentence; what's next | Sends viewers to the next episode |

### Practice-question videos (P1 to P7 and the mock exam)

| Time | Segment |
|---|---|
| 0:00 | Which section this covers, its weight, how to use the video (pause, answer, score yourself) |
| 0:30 | Question on screen with a 20-second countdown, read aloud once |
| per question | Reveal the answer, say why it is right, then why each other option is wrong |
| end | Score guide: 8 or more out of 10 means move on; fewer means rewatch the episodes listed on screen |

How to write good questions:

- Write them yourself from the exam guide objectives and the docs. The repo's `practice-questions/` folder has a starter set of 5 per section to build on.
- Make every question a scenario ("a team needs...", "a job fails with...") with four options, the way the official sample questions are written.
- Make the wrong options things that really exist and are right in some other situation. Those are the ones the exam uses.
- Check every answer against the current docs before recording. A wrong answer in a practice video does more damage than a missing video.
- Put the question text and timestamps in the description so viewers can jump.

### Edit style

Every video uses one edit style, set out in [docs/video-style.md](docs/video-style.md): the narrator stays off screen, the picture changes every few seconds to show what is being said, facts appear as highlighted screenshots of the real page, and stock b-roll with a short label covers the rest. Hands-on episodes open with a fast 60 to 90 second montage and then settle into screen recording. Each episode folder holds a narration script and a shot-by-shot edit plan; [Episode 1](episodes/ep01-roadmap/edit-plan.md) is the worked example.

### Recording

- **Tools (all free):** OBS Studio for screen and voice; DaVinci Resolve or CapCut for editing.
- **Audio first.** A cheap USB or lavalier mic in a quiet room matters more than video quality.
- **Make text readable on a phone:** record at 1080p, zoom the browser to 125-150%, hide bookmarks and extra tabs.
- **Protect yourself:** never show a personal access token, hide your email and workspace URL, use a clean browser profile.
- **Cut the waiting.** Serverless start-up and pipeline runs take time; pause recording or cut in the edit.
- **Script the fast parts, outline the demos.** The opening minute of every video, and the whole of a roadmap or concept video, is scripted line by line, because each line is one shot. For the hands-on demo, a bullet outline plus a rehearsed run sounds more natural and is faster to make.
- **Batch it:** build two or three labs in one session, record in the next, edit in a third.

### Publishing

- **Title:** topic first, exam second. Example: `Auto Loader Explained | Databricks Data Engineer Associate 2026 (Ep 8)`. Roadmap and strategy videos put the outcome first instead, as Episode 1 does.
- **Description:** the exam objective covered, chapter timestamps, link to the GitHub folder, link to the full playlist, the date you recorded it.
- **Thumbnail:** two to four large words plus the episode number; keep one style for the whole playlist.
- **Playlist order** follows the exam guide, so a viewer can go top to bottom.
- **Pinned comment** for corrections. Features get renamed often; a pinned fix is quicker than re-recording.

### What sets this playlist apart

Updated 2026 content already exists, including a 12-hour single-video course and at least one multi-part Free Edition series. The view counts are in [docs/youtube-research.md](docs/youtube-research.md): full courses and short roadmap videos with an outcome in the title get the most views, and most of the biggest videos predate the May 2026 exam. A playlist of short episodes can still stand out by offering:

- One searchable video per objective, so someone stuck on a single topic can find it
- One continuous project instead of unrelated demos
- Clear statements of what Free Edition cannot do and how to study those topics anyway
- Original practice questions in every episode
- A real exam attempt at the end
- One full-course video once the playlist is complete, made by joining the teaching episodes with chapters, because that is the format with the most views

### Rules to stay on the right side of

- **No real exam questions.** Certification terms include confidentiality obligations. Write your own questions, and never use or recommend exam dumps. After your exam, describe the experience, not the content.
- **Don't copy the sample questions** from the exam guide word for word. Explain the topics and write your own versions.
- **State that the series is independent** and not affiliated with or endorsed by Databricks.
- **Free Edition is for non-commercial use.** If you plan to monetize the channel, read the Free Edition terms first.
- **Don't paste Academy slides** into your videos. Draw your own diagrams.

---

## 8. Schedule: 11 weeks to exam

About four videos a week, 46 in total. If that is too fast, keep the study and lab pace and let publishing lag; the learning comes from building and recording, not from the upload date.

| Week | Dates | Study and build | Record |
|---|---|---|---|
| 1 | Nov 23-29 | Free Edition account, clone the repo, run the data generator, install the local lab; Academy courses 1 and 2 | Ep 1-2 |
| 2 | Nov 30-Dec 6 | Academy courses 3 and 4. **Finish all four by Dec 8** | Ep 3-5, P1 |
| 3 | Dec 7-13 | Ingestion labs | Ep 6-9 |
| 4 | Dec 14-20 | Voucher email due Dec 14. **Book the exam** for early February | Ep 10-12, P2 |
| 5 | Dec 21-27 | Transformation labs | Ep 13-16 |
| 6 | Dec 28-Jan 3 | Pipelines, gold layer, quality, tuning | Ep 17-20, P3 |
| 7 | Jan 4-10 | Lakeflow Jobs | Ep 21-24, P4 |
| 8 | Jan 11-17 | Git folders, bundles, GitHub Actions | Ep 25-28, P5 |
| 9 | Jan 18-24 | Monitoring, Spark UI on local PySpark, clustering | Ep 29-32, P6 |
| 10 | Jan 25-31 | Governance. Re-read the exam guide for changes | Ep 33-36, P7 |
| 11 | Feb 1-7 | Mock exams, revise weak sections, **sit the exam** | Ep 37-38, then Ep 39 |

Booking the exam in week 4 gives the whole project a deadline. Online exams can be rescheduled without a fee up to 24 hours before the start time.

### Ready-to-book checklist

- [ ] Every lab in the playlist rebuilt from a blank notebook without notes
- [ ] All sample questions in the exam guide answered correctly, with the reason each wrong option is wrong
- [ ] 80% or better on two different practice tests written for the May 2026 version
- [ ] Each of the 7 sections explained out loud in two minutes without notes
- [ ] Exam guide re-read within the last two weeks

---

## 9. Taking the exam at home

- Register at webassessor.com/databricks with a name that exactly matches your government photo ID.
- Use a personal computer. Work laptops often have firewalls that interfere with the proctoring software and can get the exam suspended. Virtual machines are not allowed.
- Run Kryterion's system check (webcam, microphone, internet) on the same computer and network a few days before.
- Have a quiet room, a clear desk and your original, unexpired ID. Expect an ID check on camera and possibly a room scan.
- You see an unofficial result immediately. If you pass, Databricks reviews the proctor recording before issuing the badge by email.

---

## Sources

Official:

- Exam page: https://www.databricks.com/learn/certification/data-engineer-associate
- Exam guide (August 2026): https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Associate-Exam-Guide-August-2026.pdf
- AI Prep Guide: https://www.databricks.com/sites/default/files/2026-06/ai-prep-guide-any-databricks-certification.pdf
- Certification FAQ (retakes, rescheduling, results): https://www.databricks.com/learn/certification/faq
- Certification terms and conditions: https://www.databricks.com/learn/certification/terms-and-conditions
- Advanced Learning Festival, Nov 10-Dec 8, 2026: https://community.databricks.com/t5/learning-events/databricks-advanced-learning-festival-november-10-december-08/ev-p/172328
- Free Edition limitations: https://docs.databricks.com/aws/en/getting-started/free-edition-limitations
- Free trial vs Free Edition: https://docs.databricks.com/gcp/en/getting-started/free-trial-vs-free-edition
- Serverless compute limitations: https://docs.databricks.com/compute/serverless/limitations
- Spark properties on serverless: https://docs.databricks.com/en/spark/conf
- Sample datasets: https://docs.databricks.com/data/databricks-datasets.html
- Declarative Automation Bundles: https://docs.databricks.com/dev-tools/bundles/ and FAQ https://docs.databricks.com/aws/en/dev-tools/bundles/faqs
- Lakeflow Connect overview: https://docs.databricks.com/aws/en/ingestion/overview
- Kryterion system check: https://www.kryterion.com/systemcheck/
- Kryterion ID requirements: https://www.kryterion.com/?p=4914
- Apache Spark 4.1.0 release notes (Spark Declarative Pipelines): https://spark.apache.org/releases/spark-release-4.1.0.html
- Spark Declarative Pipelines guide: https://spark.apache.org/docs/4.1.1/declarative-pipelines-programming-guide.html
- Unity Catalog open source: https://github.com/unitycatalog/unitycatalog

Community and third-party (useful, not authoritative):

- What changed in the May 2026 syllabus: https://www.alexcole.net/databricks-data-engineer-associate-2026-syllabus-changes/
- Resources mapped to each 2026 objective: https://www.alexcole.net/databricks-data-engineer-associate-2026-resource-guide/
- Free Edition and bundles thread: https://community.databricks.com/t5/get-started-discussions/free-edition-and-databricks-asset-bundles/td-p/122137
- localbricks, a community Databricks-like local notebook environment (untested): https://github.com/sbischoff-ai/localbricks
- View counts for existing exam-prep videos, checked 27 November 2026: [docs/youtube-research.md](docs/youtube-research.md)
- Existing 2026 videos to study for format: https://www.youtube.com/watch?v=3cTu6gQCEWs (12-hour course) and https://www.youtube.com/watch?v=rJspfvcfXIY (Free Edition series, part 1). Found in search results but not reviewed, so judge their quality yourself.
