# Episode 2 edit plan

**Working title:** Databricks Free Edition Setup and Your First Volume | Data Engineer Associate 2026 (Ep 2)

**Style:** [docs/video-style.md](../../docs/video-style.md). This is a hands-on episode: a scripted opening, then screen recordings broken up by slides. The narration alone is in [script.md](script.md).

**Length:** 717 words. The recorded narration, ep02_narration.mp3, runs 4:21. Screen-recording holds and the two pauses in the practice section will bring the video to about 6 minutes.

**Time column:** the real start of each line in the narration audio.

**Voice:** recorded on 27 November 2026 with the ElevenLabs clone of your voice (Multilingual v2), five takes, levelled and joined. On the Mac in Movies/Databricks DE Associate/Ep02/voice.

## Sections

| # | Section | Pill colour | Starts | Rows |
|---|---|---|---|---|
| 1 | Cold open | No pill | 0:00 | Rows 1 to 5 |
| 2 | Why it matters | Purple | 0:28 | Rows 6 to 8 |
| 3 | Free Edition in 30 seconds | Teal | 0:42 | Rows 9 to 14 |
| 4 | Sign up and look around | Gold | 1:09 | Rows 15 to 17 |
| 5 | Three-part names | Magenta | 1:30 | Rows 18 to 25 |
| 6 | FreshCart data | Green | 2:15 | Rows 26 to 33 |
| 7 | Two labs | Teal | 3:07 | Rows 34 to 34 |
| 8 | Answer and exam points | Gold | 3:18 | Rows 35 to 40 |
| 9 | Practice | Magenta | 3:45 | Rows 41 to 45 |
| 10 | Close | No pill | 4:06 | Rows 46 to 47 |

## Shot by shot

Square brackets mark the word that sits in a coloured box. Rows marked SCREEN RECORDING need footage from your Free Edition workspace.

| # | Time | Narration | Visual | On-screen text | Motion or transition |
|---|---|---|---|---|---|
| 1 | 0:00 | Here is an exam-style question. | Black text card | Exam question | Hard cut in |
| 2 | 0:02 | A team receives raw JSON and CSV files every hour. The files must be governed by Unity Catalog before anything loads them into tables. Where should they land? | Question card on a dark slide | Raw JSON and CSV, every hour. Governed by Unity Catalog. Where do they land? | Each line appears as it is spoken |
| 3 | 0:12 | A managed table? A volume? A notebook folder? Or the SQL warehouse? | Same card, four options | A Managed table / B Volume / C Notebook folder / D SQL warehouse | One option per phrase |
| 4 | 0:16 | Hold your answer. In the next few minutes you will build it yourself. | Highlighted-word card | Hold your [answer] | Cut |
| 5 | 0:20 | This is episode two. We set up Databricks Free Edition, and we start FreshCart, the one project we use for the whole playlist. | Title card | Free Edition and FreshCart. Small line: Episode 2 | Colour wipe in |
| 6 | 0:28 | This episode maps to section one of the exam: the Databricks Intelligence Platform. | Pill-header slide, purple | SECTION 1. Databricks Intelligence Platform | Pill leads in |
| 7 | 0:32 | It is only six percent of your score. But every other section stands on it. | Big overlay number over b-roll (hands typing) | 6% | Stamp in |
| 8 | 0:36 | By the end you will have three things: a workspace, a place for raw files, and messy data to practise on. | Pill-header slide, purple, checklist | TODAY. A workspace / A place for raw files / Messy data to practise on | One tick per item |
| 9 | 0:42 | First, what Free Edition is. Databricks describes it as a no-cost version for students, hobbyists, and anyone learning data and AI. | Evidence screenshot: the Free Edition page in the docs. Not captured yet; the first cut uses a quote card | Highlight: a no-cost version of Databricks. Source tag: docs.databricks.com | Push-in |
| 10 | 0:49 | It replaced the old Community Edition. | Old name, new name slide | Community Edition > Free Edition | Row appears |
| 11 | 0:52 | It has limits. Compute is serverless only. You get one small SQL warehouse. And usage is capped by a daily quota. | Pill-header slide, teal, checklist | THE LIMITS. Serverless only / One small SQL warehouse / Daily quota | One tick per sentence |
| 12 | 0:58 | Go over the quota, and compute stops for the rest of the day. Your data stays. | Evidence screenshot: the Free Edition limitations page. Not captured yet; the first cut uses a checklist slide | Highlight: compute is shut down for the rest of the day | Push-in |
| 13 | 1:03 | So we record in short sessions, and we never leave a stream running. | B-roll with label (laptop and coffee) | Short sessions | Cut |
| 14 | 1:06 | One more rule: Free Edition is not for commercial use. | Black text card | Not for commercial use | Cut |
| 15 | 1:09 | Let's sign up. Open the Free Edition page and choose a sign-up method: email, Google, or Microsoft. | SCREEN RECORDING R1: the Free Edition sign-up page, choosing a method | Label: Email, Google or Microsoft | Hide your email address |
| 16 | 1:15 | Databricks creates a workspace for you. No cluster to configure, because everything here is serverless. | SCREEN RECORDING R1: the new workspace home page | Label: Serverless | Cut out the wait |
| 17 | 1:21 | Take one minute to look around. You will live in four places: your workspace files, the catalog, the SQL editor, and jobs and pipelines. | SCREEN RECORDING R1: point at each sidebar item in turn | Labels: Workspace / Catalog / SQL editor / Jobs and pipelines | One label per item |
| 18 | 1:30 | Now the idea the exam cares about. In Unity Catalog, every object has a three-part name. | Black text card | Three-part names | Colour wipe |
| 19 | 1:36 | Catalog, then schema, then the object itself. | Diagram slide: three boxes in a row | catalog . schema . object | Each box lights on its word |
| 20 | 1:39 | The object can be a table, for rows and columns. Or a volume, for files. | Same diagram, the object box becomes two | Table: rows and columns / Volume: files | Split on 'or' |
| 21 | 1:43 | Tables are for tabular data. Volumes are for everything that is not a table yet: CSV, JSON, images, PDFs. | Two-column slide | Tables: tabular data / Volumes: CSV, JSON, images, PDFs | One column per sentence |
| 22 | 1:51 | Let's build one of each level. Open the SQL editor and run three statements. | SCREEN RECORDING R2: the SQL editor with an empty query | None | Cut |
| 23 | 1:55 | Create a catalog called FreshCart. Create a schema called raw. Create a volume called landing. | SCREEN RECORDING R2: run the three CREATE statements one at a time. The first cut uses a code card | CREATE CATALOG freshcart / CREATE SCHEMA freshcart.raw / CREATE VOLUME freshcart.raw.landing | Zoom on each statement as it is named |
| 24 | 2:01 | If your workspace does not let you create a catalog, use the default one, and create the schema and volume inside it. | Black text card | No catalog? Use the default one | Cut |
| 25 | 2:08 | Every file in that volume now has a path that starts with slash Volumes, then the catalog, the schema, and the volume. | Path card, built part by part | /Volumes/freshcart/raw/landing | One part per word |
| 26 | 2:15 | Time for data. FreshCart is a made-up online grocery store. | B-roll with label (phone over groceries, the FreshCart motif) | FreshCart | Colour wipe |
| 27 | 2:21 | Open a notebook, paste the generator script from the repo, and run it. | SCREEN RECORDING R3: new notebook, paste project/generate_freshcart.py, run the cell | None | Speed up the paste |
| 28 | 2:26 | Then call generate batch, with the volume path and batch number one. | SCREEN RECORDING R3: run the call. The first cut uses a code card | generate_batch("/Volumes/freshcart/raw/landing", batch_id=1) | Zoom on the call |
| 29 | 2:31 | Three folders appear: orders, customers, and products. | SCREEN RECORDING R3: the volume in Catalog Explorer | orders / customers / products | Labels pop on each name |
| 30 | 2:35 | The orders file has two hundred and six lines for two hundred orders. Six are duplicates, on purpose. | Big overlay numbers | 206 LINES, then 6 DUPLICATES | Stamp, then swap |
| 31 | 2:42 | Each order is JSON with a nested list of items. Customer emails are missing or in mixed case. And customer number one places about forty percent of all orders. | SCREEN RECORDING R3: one order line and the customers file. The first cut uses a checklist slide | Nested items / Messy emails / Customer 1: 40% of orders | Zoom and highlight each one |
| 32 | 2:52 | Every one of those problems is a future episode: deduplication, nested data, cleaning, and data skew. | Pill-header slide, green, checklist | COMING UP. Deduplication / Nested data / Cleaning / Data skew | One tick per item |
| 33 | 2:59 | Run the generator again with batch two whenever you need new files to arrive. That is how we will test incremental loading. | SCREEN RECORDING R3: run batch_id=2, a second orders file appears | Label: New files on demand | Cut |
| 34 | 3:07 | A quick reminder from episode one. Free Edition is the main lab. The laptop lab, with open-source Spark, covers what serverless cannot show, like the Spark UI. | Two-column slide | Free Edition: the main lab / Laptop: the Spark UI and more | One column per sentence |
| 35 | 3:18 | Back to the question. Where do governed raw files land? | The question card returns | Where do governed raw files land? | Cut |
| 36 | 3:22 | In a volume. Answer B. | Same card, option B lights up green | B Volume | Pop |
| 37 | 3:23 | A managed table holds rows, not raw files. A notebook folder is not governed data storage. And a SQL warehouse is compute, not storage. | Same card, each wrong option greys out with a short reason | A: rows, not files / C: not governed storage / D: compute, not storage | One per sentence |
| 38 | 3:33 | Three facts to remember. One: names have three levels. Catalog, schema, object. | Pill-header slide, gold, checklist | REMEMBER. catalog.schema.object | Tick |
| 39 | 3:38 | Two: tables for tabular data, volumes for files. | Same slide | Tables: tabular. Volumes: files | Tick |
| 40 | 3:42 | Three: volume paths start with slash Volumes. | Same slide | /Volumes/... | Tick |
| 41 | 3:45 | Two quick questions. Pause after each one. | Black text card | Two quick questions | Colour wipe |
| 42 | 3:49 | One. Which of these is a valid path to a file in a volume? | Question card with four options. Hold three seconds after the line so viewers can answer | A /Volumes/freshcart/raw/landing/orders/batch1.json / B freshcart.raw.landing.orders / C /dbfs/landing/orders / D s3://landing/orders | Options appear together |
| 43 | 3:52 | The first one. Slash Volumes, catalog, schema, volume, then the file path. | Same card, A lights up | A | Pop |
| 44 | 3:58 | Two. You exceed the Free Edition daily quota. What happens? | Question card with four options. Hold three seconds | A Your data is deleted / B Compute stops for the day / C You are billed / D The workspace is deleted | Options appear together |
| 45 | 4:03 | Compute stops for the rest of the day, and your data stays. | Same card, B lights up | B | Pop |
| 46 | 4:06 | That is the lab and the project. The SQL and the generator are in the repo, linked below. | Resources card | Links in the description | Cut |
| 47 | 4:12 | Next episode: the platform architecture. Lakehouse, Delta Lake, and Unity Catalog in one diagram. Subscribe so you do not miss it. | Subscribe animation, then end screen | Next: Episode 3 | End screen holds 10 to 15 seconds |

## Screen recordings needed

| ID | What to record | Rows |
|---|---|---|
| R1 | Free Edition sign-up page, the new workspace home, then the sidebar. Hide your email address and the workspace URL | 15 to 17 |
| R2 | SQL editor: run the three CREATE statements from project/README.md, then open the volume in Catalog Explorer | 22, 23, 25 |
| R3 | Notebook: paste project/generate_freshcart.py, run generate_batch for batch 1, open the three folders, look at one order line and the customers file, then run batch 2 | 27 to 29, 31, 33 |

## Other assets

- B-roll, reused from Episode 1: hands typing (row 7), laptop and coffee (row 13), phone over groceries (row 26), grocery bag at the door (row 46).
- Evidence screenshots to capture: the Free Edition docs page (row 9) and the Free Edition limitations page (row 12).
- No logos are needed.

## Check before recording

1. Whether your Free Edition workspace lets you create a catalog. If not, use the default catalog and keep row 24.
2. That the generator writes 206 lines for batch 1. The script says so in row 30, and the number comes from the code, not from a run.
3. The names of the sidebar items in row 17. The narration names four areas in general terms so that a renamed menu does not break it.
4. The two practice questions are original. Check both answers against the docs once more before publishing.
