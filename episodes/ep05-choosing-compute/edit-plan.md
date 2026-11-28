# Episode 5 edit plan

**Working title:** Databricks Compute Explained: Serverless vs All-Purpose vs Jobs vs SQL Warehouse | Data Engineer Associate 2026 (Ep 5)

**Style:** [docs/video-style.md](../../docs/video-style.md). A concept episode: one four-tile grid built in steps, a cost section, three scenarios, then a short look at Free Edition. The narration alone is in [script.md](script.md).

**Length:** 524 words. The recorded narration, ep05_narration.mp3, runs 3:33. With the scenario and practice pauses, about 4 minutes.

**Time column:** the real start of each line in the narration audio.

**Voice:** recorded on 28 November 2026 with the ElevenLabs clone of your voice (Multilingual v2), five takes, levelled and joined, 3,180 credits. On the Mac in Movies/Databricks DE Associate/Ep05/voice.

## Sections

| # | Section | Pill colour | Starts | Rows |
|---|---|---|---|---|
| 1 | Cold open | No pill | 0:00 | Rows 1 to 5 |
| 2 | Why it matters | Purple | 0:24 | Rows 6 to 7 |
| 3 | Four kinds of compute | Teal | 0:35 | Rows 8 to 15 |
| 4 | The cost model | Gold | 1:20 | Rows 16 to 20 |
| 5 | Three scenarios | Magenta | 1:50 | Rows 21 to 27 |
| 6 | In Free Edition | Green | 2:18 | Rows 28 to 30 |
| 7 | Answer and exam points | Gold | 2:35 | Rows 31 to 36 |
| 8 | Practice | Magenta | 3:06 | Rows 37 to 41 |
| 9 | Close | No pill | 3:22 | Rows 42 to 43 |

## Shot by shot

Square brackets mark the word that sits in a coloured box. THE GRID is one slide that grows from row 9 to row 15 and comes back whole in row 42. Row 29 needs footage from your Free Edition workspace.

| # | Time | Narration | Visual | On-screen text | Motion or transition |
|---|---|---|---|---|---|
| 1 | 0:00 | Here is an exam-style question. | Black text card | Exam question | Hard cut in |
| 2 | 0:02 | A team runs a Python notebook as a scheduled job every night. It needs no special cluster settings. Which compute should run it? | Question card on a dark slide | A Python notebook runs as a nightly job. No special cluster settings. Which compute? | Each line appears as it is spoken |
| 3 | 0:10 | An all-purpose cluster that stays on? Serverless compute for jobs? A SQL warehouse? Or a developer's laptop? | Same card, four options | A All-purpose cluster, always on / B Serverless compute for jobs / C SQL warehouse / D A developer's laptop | One option per phrase |
| 4 | 0:17 | Hold your answer. By the end you will be able to pick compute for any workload. | Highlighted-word card | Pick the right [compute] | Cut |
| 5 | 0:21 | This is episode five: choosing compute. | Title card | Choosing compute. Badge: EP 5 | Colour wipe in |
| 6 | 0:24 | This is objective two of section one: compute services, their characteristics, limitations and cost models. | Quote card from the exam guide, section 1, objective 2 | characteristics, limitations, and cost models. Source tag: Exam guide, August 2026 | Highlighter sweep |
| 7 | 0:30 | And the exam asks it as scenarios. Here is a workload. Which compute fits? | Black text card | Workload in, compute out | Cut |
| 8 | 0:35 | There are four names to know. | Black text card | Four names | Cut |
| 9 | 0:37 | One: serverless compute. Databricks manages the settings. It starts fast and scales automatically. | THE GRID, tile 1 lit | Serverless: managed for you, fast start, auto scaling | Pill: FOUR KINDS OF COMPUTE. Tile pops on 'serverless' |
| 10 | 0:43 | Databricks recommends it for most workloads: notebooks, jobs, and pipelines. | THE GRID, tile 1 with a green tag | Recommended for most workloads | Tag pops on 'recommends' |
| 11 | 0:49 | Two: all-purpose compute. A cluster you create, stop and restart yourself, used to analyze data in notebooks. | THE GRID, tile 2 lit | All-purpose: your cluster, for interactive notebooks | Tile pops |
| 12 | 0:57 | Three: jobs compute. The job scheduler creates it when a job starts, and it terminates when the job is complete. | THE GRID, tile 3 lit | Jobs compute: created for the job, terminates after | Tile pops |
| 13 | 1:04 | You cannot restart it. The next run gets a new one. | THE GRID, tile 3 with a red tag | Cannot be restarted | Tag pops |
| 14 | 1:08 | Four: SQL warehouses. Compute built for SQL: queries, dashboards and BI tools. | THE GRID, tile 4 lit | SQL warehouse: queries, dashboards, BI | Tile pops |
| 15 | 1:15 | They come in three types: serverless, pro and classic. Databricks recommends serverless. | Three chips under tile 4, the first one lit | Serverless / Pro / Classic | One chip per word, first chip turns green on 'recommends' |
| 16 | 1:20 | Now the cost model, because the exam asks about it. | Black text card, the word in a gold box | The [cost] model | Colour wipe |
| 17 | 1:24 | You pay for compute in Databricks Units, or DBUs, for as long as the compute is running. | Big overlay phrase on a dark slide | DBU = Databricks Unit | Pops on 'DBUs' |
| 18 | 1:30 | An all-purpose cluster bills while it is on, even when no code is running. So set auto-termination. | Timeline slide: a long bar with a short busy part and a long idle part | All-purpose: you pay for idle time. Label: Set auto-termination | Idle part turns red, label pops on 'auto-termination' |
| 19 | 1:39 | Jobs compute stops when the job ends, so you do not pay for idle time. It is also priced lower than all-purpose compute. | Timeline slide: a short bar that ends with the job | Jobs compute: no idle time, lower price | Bar draws, tag pops on 'lower' |
| 20 | 1:46 | And with serverless, there is no idle cluster to forget. | Black text card | Serverless: nothing left running | Cut |
| 21 | 1:50 | Three scenarios. Pick before I answer. | Black text card | Three scenarios | Colour wipe |
| 22 | 1:53 | One. Analysts run dashboards and ad hoc SQL all day. | Scenario card | 1. Dashboards and ad hoc SQL, all day | Cut |
| 23 | 1:58 | A SQL warehouse. Serverless if you have it. | Same card with the answer in a green box | SQL warehouse | Answer pops |
| 24 | 2:01 | Two. A nightly job needs a custom cluster setting that serverless does not offer. | Scenario card | 2. Nightly job, custom cluster setting | Cut |
| 25 | 2:06 | Classic jobs compute. | Same card with the answer | Classic jobs compute | Answer pops |
| 26 | 2:08 | Three. You need the RDD API, or the R language, in a notebook. | Scenario card | 3. RDD API or R in a notebook | Cut |
| 27 | 2:13 | Classic all-purpose compute. Serverless does not support them. | Same card with the answer | Classic all-purpose compute | Answer pops |
| 28 | 2:18 | What about our lab? Free Edition gives you serverless compute and one small SQL warehouse. | Two-column slide | Free Edition: Serverless compute / One small SQL warehouse | One column per phrase |
| 29 | 2:24 | So in a notebook, the compute menu shows Serverless. In the SQL editor, it shows the warehouse. | SCREEN RECORDING R1: a notebook's compute menu, then the SQL editor's warehouse menu | Notebook: Serverless / SQL editor: the warehouse | Zoom on each menu |
| 30 | 2:30 | You cannot create a classic cluster there. That is why we use the laptop lab for the Spark UI. | B-roll with label (laptop and coffee, the lab motif from Episode 1) | Spark UI: on the laptop | Label on 'laptop' |
| 31 | 2:35 | Back to the question. A nightly Python notebook with no special settings. | Question card returns | Which compute? | Cut |
| 32 | 2:40 | Serverless compute for jobs. Answer B. | Same card, option B lit green | B Serverless compute for jobs | Green box on 'B' |
| 33 | 2:43 | An all-purpose cluster is not optimized for automated work, and Databricks says to avoid it for jobs. A SQL warehouse is for SQL, not a Python notebook. | Same card, A and C with a short reason each | A not for automated work / C SQL only | One reason per sentence |
| 34 | 2:53 | Three facts to remember. One: serverless first. | Pill-header slide: REMEMBER | 1 Serverless first | Tick 1 |
| 35 | 2:56 | Two: jobs compute for automated runs, all-purpose for interactive work, SQL warehouses for SQL. | Same slide | 2 Jobs: automated. All-purpose: interactive. Warehouse: SQL | Tick 2 |
| 36 | 3:03 | Three: jobs compute terminates when the job ends. | Same slide | 3 Jobs compute terminates with the job | Tick 3 |
| 37 | 3:06 | Two quick questions. Pause after each one. | Black text card | Practice | Colour wipe |
| 38 | 3:10 | One. What happens to jobs compute when the job completes? | Question card with four options | A It keeps running / B It terminates / C It becomes all-purpose / D It pauses | Hold 4 seconds for the pause |
| 39 | 3:14 | It terminates. And you cannot restart it. | Same card, B lit green | B It terminates | Green box |
| 40 | 3:16 | Two. Which SQL warehouse type does Databricks recommend? | Question card with four options | A Classic / B Pro / C Serverless / D All-purpose | Hold 4 seconds for the pause |
| 41 | 3:21 | Serverless. | Same card, C lit green | C Serverless | Green box |
| 42 | 3:22 | That is compute. Four names, one rule: serverless first, classic when you need control. | THE GRID, all four tiles, then the rule as a card | Serverless first. Classic for control | Slow push-in, then cut to the card |
| 43 | 3:28 | Next episode: practice questions for the whole platform section. Subscribe so you do not miss it. | End card with subscribe | Next: P1, practice questions on the platform | Subscribe pops on the word |

## First cut

Ep05_first_cut.mp4 (3:35) is on the Mac in Movies/Databricks DE Associate/Ep05/work. Row 29 is a labelled placeholder for screen recording R1, row 6 is a designed quote card instead of a capture of the exam guide, and the pauses are not added yet. Music and the outro are missing.

## Assets

| Shot | What to record or capture | Row |
|---|---|---|
| R1 | In Free Edition: open a notebook and click the compute menu (it shows Serverless), then open the SQL editor and click the warehouse menu. Hide your email and the workspace URL | 29 |
| E1 | Exam guide, August 2026, section 1, the second objective | 6 |

B-roll: row 30 reuses the laptop and coffee clip from Episode 1.

## Decisions that are yours

1. Rows 18 and 19 state the cost model in words only. No prices are shown, because prices differ by cloud, region and plan.
2. The grid shows three warehouse types as chips under SQL warehouse. Episode 5 does not explain pro and classic further.
3. Pauses are not in the cut. Add about 3 seconds after rows 22, 24 and 26, and 4 seconds after rows 38 and 40, if you want them.
