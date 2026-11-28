# Episode 3 edit plan

**Working title:** Databricks Architecture in One Diagram: Lakehouse, Delta Lake, Unity Catalog | Data Engineer Associate 2026 (Ep 3)

**Style:** [docs/video-style.md](../../docs/video-style.md). A concept episode: one diagram built in steps, then a short demo in Catalog Explorer. The narration alone is in [script.md](script.md).

**Length:** 666 words, about 4 minutes of narration. With the demo holds and the two practice pauses, about 5 minutes.

**Time column:** an estimate from the word count. Replace it with real times once the narration is recorded.

**Voice:** not recorded. At the rate of Episode 2 (4,122 credits for 717 words) this one is about 3,900 ElevenLabs credits.

## Sections

| # | Section | Pill colour | Starts | Rows |
|---|---|---|---|---|
| 1 | Cold open | No pill | 0:00 | Rows 1 to 5 |
| 2 | Why it matters | Purple | 0:24 | Rows 6 to 7 |
| 3 | The lakehouse | Teal | 0:34 | Rows 8 to 11 |
| 4 | Control plane and compute plane | Gold | 0:54 | Rows 12 to 17 |
| 5 | Delta Lake | Teal | 1:28 | Rows 18 to 22 |
| 6 | Unity Catalog | Purple | 1:50 | Rows 23 to 30 |
| 7 | Demo: Catalog Explorer | Green | 2:34 | Rows 31 to 35 |
| 8 | Answer and exam points | Gold | 2:58 | Rows 36 to 41 |
| 9 | Practice | Magenta | 3:25 | Rows 42 to 46 |
| 10 | Close | No pill | 3:47 | Rows 47 to 48 |

## Shot by shot

Square brackets mark the word that sits in a coloured box. Rows marked SCREEN RECORDING need footage from your Free Edition workspace. THE DIAGRAM is one slide that grows from row 12 to row 17 and comes back whole in row 47.

| # | Time | Narration | Visual | On-screen text | Motion or transition |
|---|---|---|---|---|---|
| 1 | 0:00 | Here is an exam-style question. | Black text card | Exam question | Hard cut in |
| 2 | 0:01 | A data engineer runs a notebook on serverless compute. Where does that compute run? | Question card on a dark slide | A notebook runs on serverless compute. Where does that compute run? | Each line appears as it is spoken |
| 3 | 0:06 | In the control plane? In the serverless compute plane, inside the Databricks account? In the customer's own cloud account? Or on the engineer's laptop? | Same card, four options | A Control plane / B Serverless compute plane, in the Databricks account / C The customer's cloud account / D The engineer's laptop | One option per phrase |
| 4 | 0:15 | Hold your answer. One diagram will settle it. | Highlighted-word card | One [diagram] | Cut |
| 5 | 0:18 | This is episode three: the Databricks platform architecture. The lakehouse, Delta Lake, and Unity Catalog. | Title card | Platform architecture. Small line: Lakehouse, Delta Lake, Unity Catalog. Badge: EP 3 | Colour wipe in |
| 6 | 0:24 | This is objective one of section one: the core components of the platform. | Evidence screenshot: the exam guide, section 1, objective 1 highlighted | Source tag: Exam guide, August 2026 | Slow push-in, highlighter sweep |
| 7 | 0:28 | Section one is six percent of the exam. But these three ideas sit under every other question. | Section weights bar chart from Episode 1, section 1 lit | 6% | Bar lights on 'six percent' |
| 8 | 0:34 | Start with the word lakehouse. A data lake stores any file cheaply, but gives you no guarantees. | B-roll with label (server racks or a storage aisle) | Data lake: any file, no guarantees | Label on 'data lake' |
| 9 | 0:41 | A data warehouse gives you guarantees, but only for the tables you loaded into it. | B-roll with label (an ordered warehouse or archive shelves) | Data warehouse: guarantees, tables only | Label on 'warehouse' |
| 10 | 0:46 | A lakehouse combines the two: open files in cloud object storage, with warehouse-style tables on top. | Two-box slide that merges into one | Lake + warehouse = [lakehouse] | Boxes slide together on 'combines' |
| 11 | 0:52 | On Databricks, three pieces make that work. | Black text card | Three pieces | Cut |
| 12 | 0:54 | Piece one: where things run. Databricks operates out of a control plane and a compute plane. | THE DIAGRAM, step 1: two empty boxes side by side | Control plane / Compute plane | Pill: WHERE THINGS RUN. Boxes draw in on their names |
| 13 | 1:00 | The control plane holds the backend services that Databricks manages, including the web application you log in to. | THE DIAGRAM, step 2: control plane box fills | Control plane: backend services, web application | Items pop in |
| 14 | 1:07 | The compute plane is where your data is processed. And there are two kinds. | THE DIAGRAM, step 3: compute plane box splits in two | Compute plane: where data is processed | Split on 'two kinds' |
| 15 | 1:12 | Serverless compute runs in a serverless compute plane, inside your Databricks account. | THE DIAGRAM, step 4: left half lit | Serverless compute plane: in your Databricks account | Highlight left half |
| 16 | 1:16 | Classic compute runs in your own cloud account: your AWS, Azure, or Google Cloud network. | THE DIAGRAM, step 5: right half lit | Classic compute plane: in your cloud account | Highlight right half |
| 17 | 1:22 | Free Edition is serverless only, so everything we run in this playlist uses the first kind. | Same diagram, right half dimmed, small Free Edition tag on the left half | Free Edition: serverless only | Dim on 'serverless only' |
| 18 | 1:28 | Piece two: how tables are stored. Delta Lake. | Black text card, then the name in a teal box | Piece two: [Delta Lake] | Colour wipe |
| 19 | 1:30 | A Delta table is Parquet data files, plus a transaction log. | Slide: a stack of file icons, then a log icon beside it | Parquet files + transaction log | Log appears on 'plus' |
| 20 | 1:34 | That log is what gives you ACID transactions, table history, and time travel. | Pill-header slide with ticks | THE LOG GIVES YOU: ACID transactions / Table history / Time travel | One tick per item |
| 21 | 1:39 | And Delta Lake is the default. Unless you say otherwise, every table you create on Databricks is a Delta table. | Evidence screenshot: the Delta Lake docs page, the default-format sentence highlighted | Source tag: docs.databricks.com | Highlighter sweep |
| 22 | 1:46 | We will prove that hands-on in the next episode. | Black text card | Episode 4: hands-on | Cut |
| 23 | 1:50 | Piece three: who can see what. Unity Catalog. | Black text card, then the name in a purple box | Piece three: [Unity Catalog] | Colour wipe |
| 24 | 1:53 | Unity Catalog is the governance layer: one place to manage permissions for tables, files, and models. | B-roll with label (a key card or a locked door) | One place for permissions | Label on 'one place' |
| 25 | 1:58 | At the top is the metastore. Under it, three levels: catalog, schema, and then the object. | Tree diagram built level by level | Metastore / Catalog / Schema / Object | One level per word |
| 26 | 2:04 | The objects are tables, views, volumes, functions, and models. | Same tree, the object box fans out into five | Table / View / Volume / Function / Model | One per word |
| 27 | 2:08 | So a full name always has three parts. For the volume we built last time: FreshCart, dot, raw, dot, landing. | Name card, built part by part, monospace | freshcart.raw.landing | One part per word |
| 28 | 2:15 | One more distinction the exam likes: managed or external. | Black text card | Managed or external? | Cut |
| 29 | 2:18 | With a managed table, Unity Catalog manages the files for you. Databricks recommends managed tables for most workloads. | Two-column slide, left column | Managed: Unity Catalog manages the files | Left column lights |
| 30 | 2:25 | With an external table, the files stay in a storage location that you manage. Unity Catalog governs access, but it does not control the files. | Two-column slide, right column | External: you manage the files | Right column lights. Small tag: more in Episode 33 |
| 31 | 2:34 | Let's see it in the workspace. Open Catalog in the sidebar. | SCREEN RECORDING R1: the workspace sidebar, click Catalog | Pill: DEMO | Cut, zoom on the sidebar |
| 32 | 2:38 | Here is the catalog from episode two, its schema, and the volume with our raw files. | SCREEN RECORDING R1: expand freshcart, raw, landing in Catalog Explorer | Catalog / Schema / Volume, as each one opens | Highlight box on each level |
| 33 | 2:44 | Click the catalog, then Permissions. A privilege granted on a catalog is inherited by everything inside it. | SCREEN RECORDING R1: the Permissions tab of the catalog | Granted on the catalog = inherited below | Zoom on the tab |
| 34 | 2:50 | Now the SQL editor. Run USE CATALOG and USE SCHEMA, and short names resolve inside them. | SCREEN RECORDING R2: run USE CATALOG freshcart; USE SCHEMA raw; then LIST or a short-name query | USE CATALOG freshcart / USE SCHEMA raw | Zoom on each statement |
| 35 | 2:56 | Without them, write all three parts. | Name card again | catalog.schema.object | Cut |
| 36 | 2:58 | Back to the question. Where does serverless compute run? | Question card returns, dimmed | Where does serverless compute run? | Cut |
| 37 | 3:01 | In the serverless compute plane, inside the Databricks account. Answer B. | Same card, option B lit green | B Serverless compute plane | Green box on 'B' |
| 38 | 3:05 | The control plane manages; it does not process your data. And the customer's cloud account is where classic compute runs. | Same card, A and C struck through with a short reason each | A manages, does not process / C is classic compute | One strike per sentence |
| 39 | 3:12 | Three facts to remember. One: the control plane manages, the compute plane processes. | Pill-header slide: EXAM POINTS | 1 Control plane manages, compute plane processes | Tick 1 |
| 40 | 3:17 | Two: Delta is Parquet plus a transaction log, and it is the default. | Same slide | 2 Delta = Parquet + transaction log, the default | Tick 2 |
| 41 | 3:22 | Three: catalog, schema, object. Three levels under one metastore. | Same slide | 3 catalog.schema.object under one metastore | Tick 3 |
| 42 | 3:25 | Two quick questions. Pause after each one. | Black text card | Practice | Colour wipe |
| 43 | 3:28 | One. What does Delta Lake add on top of Parquet files? | Question card with four options | A An index server / B A transaction log / C A SQL warehouse / D A metastore | Hold 4 seconds after the question for the pause |
| 44 | 3:32 | A transaction log. That is what makes ACID and time travel possible. | Same card, B lit green | B A transaction log | Green box |
| 45 | 3:36 | Two. Which of these is not a level in a three-part name: catalog, schema, workspace, or table? | Question card with four options | A Catalog / B Schema / C Workspace / D Table | Hold 4 seconds for the pause |
| 46 | 3:42 | Workspace. A workspace is where you work, not part of an object's name. | Same card, C lit green | C Workspace | Green box |
| 47 | 3:47 | That is the platform in one diagram. The notes for this episode are in the repo, linked below. | The finished diagram, full frame, then a resources card | Links in the description | Slow push-in |
| 48 | 3:53 | Next episode: Delta Lake hands-on. We create a table, change it, and travel back in time. Subscribe so you do not miss it. | End card with subscribe | Next: Episode 4, Delta Lake hands-on | Subscribe pops on the word |

## Assets

### Screen recordings

| Shot | What to record | Rows |
|---|---|---|
| R1 | Catalog Explorer: open Catalog, expand freshcart, raw and landing, then the Permissions tab of the catalog. Hide your email and the workspace URL | 31 to 33 |
| R2 | SQL editor: USE CATALOG freshcart; USE SCHEMA raw; then one query that uses a short name | 34 |

### Evidence screenshots

| Shot | Page | Sentence to highlight | Row |
|---|---|---|---|
| E1 | Exam guide, August 2026, section 1 | The first objective, on the core components of the platform | 6 |
| E2 | "What is Delta Lake in Databricks?" in the docs | The sentence that says all tables on Databricks are Delta tables unless otherwise specified | 21 |

### B-roll

Three clips, each with a label: a data lake stand-in (row 8), a warehouse stand-in (row 9) and an access or lock shot (row 24). Same rules as Episode 1: one free licence, no faces in distress, no brand names in shot.

### Slides to build

| Kind | Rows |
|---|---|
| THE DIAGRAM: control plane, serverless compute plane, classic compute plane | 12 to 17, 47 |
| Lake plus warehouse merge | 10 |
| Parquet files plus transaction log | 19 |
| Unity Catalog tree: metastore, catalog, schema, five objects | 25, 26 |
| Managed and external, two columns | 29, 30 |
| Question cards | 2, 3, 36 to 38, 43 to 46 |
| Pill-header slides | 20, 39 to 41 |
| Black and highlighted-word cards | 1, 4, 11, 18, 22, 23, 28, 42 |
| Name cards | 27, 35 |
| Title and end cards | 5, 47, 48 |

Reuse the section weights chart from Episode 1 for row 7.

## Rhythm check

- Rows 1 to 11 and 18 to 30 change picture every 3 to 6 seconds.
- Rows 12 to 17 hold one diagram for about 35 seconds while it builds, which the style allows for a list slide.
- Rows 31 to 34 are the demo: about 25 seconds of screen recording, broken by the name card in row 35.
- Colour wipes mark section changes only: rows 5, 18, 23 and 42.

## Decisions that are yours

1. The diagram is drawn in your colours and does not copy the diagram in the Databricks docs. Say so if you would rather show the docs diagram as an evidence screenshot.
2. Rows 28 to 30 give managed and external one slide here; Episode 33 covers them fully. Cut them if you want this episode shorter.
3. The practice pauses are 4 seconds each. Lengthen them if you want viewers to have more time.
