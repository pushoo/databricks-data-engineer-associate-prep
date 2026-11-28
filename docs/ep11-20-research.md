# Episodes 11 to 20: YouTube research and plan

Checked 28 November 2026, from Canada, in the built-in browser. View counts are what YouTube showed that day. This page follows [youtube-research.md](youtube-research.md) (27 November) and covers the next ten teaching episodes: the rest of Section 2 (Ingestion, 21%) and all of Section 3 (Transformation and Modeling, 22%).

## Method

One YouTube search per episode topic, using the words a learner would type (for example "lakeflow connect databricks", "pyspark drop duplicates window function"). The top results were recorded with channel, views, age and length. A few top videos were opened to read their descriptions and the first page of comments, because comments show what viewers still could not find.

## What viewers are asking for (from comments)

| Theme | Where it came up | What we do about it |
|---|---|---|
| "Where can I download the notebooks and data files?" | Two separate comments on the Ease With Data Auto Loader video (64K views) | Every episode already has a notebook in `episodes/`, and the generator makes the data. The repo must be public before Ep 1 goes out |
| Courses are too long, too much live debugging | Several comments on the freeCodeCamp course (309K views, 7.5 hours) | Keep episodes tight. Show the result, not the troubleshooting |
| Content is out of date ("DLT has been deprecated, the syntax is different") | freeCodeCamp comments | Ep 17 uses the current Lakeflow Spark Declarative Pipelines syntax and says the old name once |
| "Please update your notes for the May 2026 exam" | Pathfinder Analytics comments (97K views) | Put "2026" and the section number in every title and description |
| "Make a video on file notification mode" | Ease With Data Auto Loader comments | Added to Ep 8 (directory listing vs file notification) |
| "How do I trigger the load automatically when a file lands?" | Ease With Data Auto Loader comments | Ep 23, file arrival triggers. Say it in Ep 12 as a teaser |
| "How do I ingest from SQL Server or an API?" | Ease With Data Auto Loader comments | Ep 11 (Lakeflow Connect) and Ep 12 (JDBC and REST) |

## Topic by topic

| Ep | Topic | What already exists (views, age, length) | Gap we can fill |
|---|---|---|---|
| 11 | Lakeflow Connect | Databricks official 16K (1y, 9:37); DataBeli 14K (9mo, 15:37); Ease With Data SQL Server connector 11K (8mo, 47:36); Thomas Hass, SQL Server CDC 32K (1y, 15:12) | Nobody explains standard vs managed connectors as an exam decision in under 10 minutes |
| 12 | JDBC, ODBC, REST and choosing the tool | REST ingestion videos are small and old: 4.1K (2y), 2.9K (2y), 2.5K (1y). "Auto Loader vs COPY INTO vs Lakeflow Connect" has 156 views (3mo) | The "which tool?" comparison is asked on the exam and barely covered. Also unstructured files (binaryFile), which no episode covers yet |
| 13 | Bronze to silver cleaning | Ease With Data medallion overview 52K (2y); the rest under 7K, mostly 15 to 30 minutes | Short, exam-shaped cleaning on deliberately messy data (FreshCart has nulls, mixed-case emails and duplicates) |
| 14 | Columns, rows and arrays | Raja's Data Engineering explode 46K (5y); learn by doing it 9K (2y); newer ones under 6K | Old and scattered. One episode that does add, drop, rename, split and filter with PySpark and SQL side by side |
| 15 | Joins and unions | Ease With Data join optimization 50K (2y, 28 min); Data Savvy 41K (7y); Learnomate 17K (6y); DataBeli 8.5K (1y) | Most are "interview question" videos. None pair joins with the UNION vs UNION ALL vs unionByName trap |
| 16 | Deduplication and aggregation | Every result is under 1.3K views | Clearly underserved. Cover dropDuplicates vs row_number, and approx_count_distinct, which the exam guide names |
| 17 | Lakeflow Spark Declarative Pipelines | Databricks 154K (3y, 1:27:52); Ease With Data 99K (2y); Ansh Lamba 97K (1y, 3:44:09) and 59K (11mo); Andreas Kretz 77K (6mo, 2h); Ansh Lamba "explained in 10 minutes" 26K (6mo) | The biggest demand in this block. Most of it is long or uses the old DLT syntax. A 12 to 15 minute current-syntax build is the gap |
| 18 | Gold objects: view, materialized view, streaming table, table | Databricks 12K (2y, 3:54); Ease With Data 13K (1y). A new exam-prep channel posted "Lesson 10: Materialized views vs streaming tables" the same day we searched (0 views) | Competition is starting. Our edge is one of each object on the same FreshCart data, with a refresh-behaviour table |
| 19 | Data quality checks | Ease With Data expectations 22K (1y, 18 min); the rest is Great Expectations, which is not on the exam | Expectations (warn, drop, fail) plus table constraints (NOT NULL, CHECK) in one short episode |
| 20 | Spark tuning parameters | Afaque Ahmad, shuffle partitions 57K (2y, 19 min); Raja's Data Engineering 31K (4y); Palantir partitions 28K (4y) | Change one setting, measure again, in the local lab with the Spark UI. Ties back to the data skew shown in Ep 1 |

## The plan for Episodes 11 to 20

Titles follow the pattern that worked for Ep 1 to 10: topic first, then "DE Associate 2026 (Ep N)". Each episode keeps the same shape: exam question hook, build it in Free Edition or the local lab, answer, two quick questions with the pause cue.

| Ep | Working title | Target length | Must include (from the exam guide and the research) |
|---|---|---|---|
| 11 | Lakeflow Connect Explained: Standard vs Managed Connectors | 5 to 7 min | Connection, gateway and ingestion pipeline diagram; managed connectors are configured, standard connectors are coded; local file upload. Test first whether Free Edition offers any managed connector |
| 12 | Auto Loader vs COPY INTO vs Lakeflow Connect vs REST: Which One? | 6 to 8 min | Pull a public REST API in a notebook and land a bronze table; JDBC read pattern; binaryFile for unstructured files; the decision table from PLAN.md; tease file arrival triggers (Ep 23) |
| P2 | Practice questions: Ingestion and Loading | 8 to 10 min | 10 original questions. Question videos are a proven format; ours are original and explained |
| 13 | Bronze to Silver: Cleaning Data in PySpark and SQL | 5 to 7 min | Nulls, casts, trim and lower on emails, standardizing text; write to a silver table |
| 14 | PySpark Columns, Rows and Arrays for the Exam | 5 to 7 min | withColumn, drop, withColumnRenamed, split, filter; explode recap from Ep 10 |
| 15 | Joins and Unions: Broadcast, UNION vs UNION ALL | 6 to 8 min | Inner, left, multi-key, cross, broadcast hint; union matches by position; unionByName |
| 16 | Remove Duplicates and Aggregate: dropDuplicates vs row_number | 5 to 7 min | The 6 duplicate FreshCart orders; count, approx_count_distinct, summary() |
| 17 | Lakeflow Declarative Pipelines (formerly DLT): Build Bronze to Gold | 10 to 15 min | Current syntax in SQL and Python; the pipeline graph; say "formerly Delta Live Tables" once in the title and once in the narration |
| 18 | View vs Materialized View vs Streaming Table vs Table | 6 to 8 min | One of each on the same data; freshness, cost and refresh compared in one table |
| 19 | Data Quality: Expectations and CHECK Constraints | 5 to 7 min | warn, drop, fail; NOT NULL and CHECK on a Delta table; where violations are recorded |
| 20 | Spark Tuning: Shuffle Partitions, Broadcast Threshold, AQE | 6 to 8 min | Change one setting and measure in the local lab; executor and driver memory named, not tuned (Free Edition cannot) |
| P3 | Practice questions: Transformation and Modeling | 8 to 10 min | 10 original questions |

## After Episode 12

The research on 27 November found that one long full-course video gets the most views. When Ep 12 and P2 are out, join Ep 1 to 12 into one "Sections 1 and 2" video with chapters. It costs no new recording, and it gives the playlist a long video for search.

## Read with care

One search session from one country. Views follow channel size and age as much as topic. Re-run these searches before Ep 17, which is the highest-demand topic in this block.
