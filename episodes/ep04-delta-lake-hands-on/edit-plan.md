# Episode 4 edit plan

**Working title:** Delta Lake Hands-On: History, Time Travel and RESTORE | Data Engineer Associate 2026 (Ep 4)

**Style:** [docs/video-style.md](../../docs/video-style.md). A hands-on episode: a scripted opening, then SQL panels with real results, broken up by cards. The narration alone is in [script.md](script.md).

**Length:** 514 words. The recorded narration, ep04_narration.mp3, runs 3:14. With the two practice pauses, about 3 and a half minutes.

**Time column:** the real start of each line in the narration audio.

**Voice:** recorded on 28 November 2026 with the ElevenLabs clone of your voice (Multilingual v2), five takes, levelled and joined, 3,018 credits. On the Mac in Movies/Databricks DE Associate/Ep04/voice.

## Sections

| # | Section | Pill colour | Starts | Rows |
|---|---|---|---|---|
| 1 | Cold open | No pill | 0:00 | Rows 1 to 5 |
| 2 | Why it matters | Purple | 0:21 | Rows 6 to 7 |
| 3 | Create a table | Teal | 0:35 | Rows 8 to 11 |
| 4 | Change it, then break it | Gold | 0:56 | Rows 12 to 16 |
| 5 | The history | Purple | 1:14 | Rows 17 to 19 |
| 6 | Time travel | Teal | 1:30 | Rows 20 to 22 |
| 7 | Restore | Green | 1:44 | Rows 23 to 28 |
| 8 | Answer and exam points | Gold | 2:10 | Rows 29 to 34 |
| 9 | Practice | Magenta | 2:41 | Rows 35 to 39 |
| 10 | Close | No pill | 3:00 | Rows 40 to 41 |

## Shot by shot

Square brackets mark the word that sits in a coloured box. SQL panels are drawn, not recorded: the statements and every result come from a real run on open-source Delta Lake 4.4.1 (the output file is on the Mac in Ep04/footage), and row 8 says so in the narration.

| # | Time | Narration | Visual | On-screen text | Motion or transition |
|---|---|---|---|---|---|
| 1 | 0:00 | Here is an exam-style question. | Black text card | Exam question | Hard cut in |
| 2 | 0:02 | Someone ran a delete on a Delta table and removed the wrong rows. Which command brings the table back? | Question card on a dark slide | A DELETE removed the wrong rows from a Delta table. Which command brings it back? | Each line appears as it is spoken |
| 3 | 0:07 | Undrop table? Restore table, to an earlier version? Vacuum? Or describe history? | Same card, four options | A UNDROP TABLE / B RESTORE TABLE ... TO VERSION AS OF / C VACUUM / D DESCRIBE HISTORY | One option per phrase |
| 4 | 0:13 | Hold your answer. In the next four minutes we will break a table on purpose, and fix it. | Highlighted-word card | Break it. [Fix] it. | Cut |
| 5 | 0:18 | This is episode four: Delta Lake, hands-on. | Title card | Delta Lake hands-on. Badge: EP 4 | Colour wipe in |
| 6 | 0:21 | Last episode we said a Delta table is Parquet files plus a transaction log. Today you will see that log work. | Slide from Episode 3: Parquet data files + Transaction log | Parquet data files + Transaction log | The log box pulses on 'that log' |
| 7 | 0:28 | It is still section one of the exam. And these commands come back in ingestion, transformation, and troubleshooting. | Pill-header slide with ticks | SECTION 1, AND AGAIN IN: Ingestion / Transformation / Troubleshooting | One tick per word |
| 8 | 0:35 | The outputs on screen come from open-source Delta Lake, running locally. The same commands work in Databricks. | Black text card with a small source line | Same commands in Databricks. Small: output from open-source Delta Lake 4.4.1 | Cut |
| 9 | 0:42 | Create a table called products demo, with three columns. On Databricks you can leave out using delta, because Delta is the default. | SQL panel: the CREATE TABLE statement | CREATE TABLE products_demo (product_id INT, product_name STRING, unit_price DOUBLE) USING DELTA. Label: USING DELTA is optional on Databricks | Statement types in; label pops on 'leave out' |
| 10 | 0:50 | Insert three products: bananas, milk, and a sourdough loaf. | SQL panel: the INSERT statement | INSERT INTO products_demo VALUES (101, 'Bananas', 0.59), (104, 'Whole Milk 2L', 4.19), (107, 'Sourdough Loaf', 4.79) | One row of values per word |
| 11 | 0:54 | Select from it. Three rows. | SQL panel: SELECT with the real result table | SELECT * FROM products_demo: three rows | Result fades in on 'three' |
| 12 | 0:56 | Now a price change. Update bananas to sixty-nine cents. | SQL panel: the UPDATE statement | UPDATE products_demo SET unit_price = 0.69 WHERE product_id = 101 | Pill: CHANGE IT. Statement types in |
| 13 | 1:00 | One row affected. | Same panel with the real result | num_affected_rows: 1 | Result pops |
| 14 | 1:01 | And now the mistake. Delete every product that costs more than four dollars. | SQL panel: the DELETE statement, red border | DELETE FROM products_demo WHERE unit_price > 4. Label: The mistake | Label pops on 'mistake' |
| 15 | 1:05 | Two rows gone. Only bananas are left. | SQL panel: SELECT with the real one-row result | num_affected_rows: 2, then the table with one row | Rows cross out, one row stays |
| 16 | 1:08 | In a plain Parquet folder, that data would be lost. In Delta, it is not. | Black text card | Lost? [Not in Delta.] | Cut |
| 17 | 1:14 | Run describe history. | SQL panel: DESCRIBE HISTORY products_demo | DESCRIBE HISTORY products_demo | Pill: THE LOG. Statement types in |
| 18 | 1:15 | One row per version. Version zero, create table. Version one, the insert, which the log calls write. Version two, update. Version three, delete. | Same panel with the real history table, four rows | 0 CREATE TABLE / 1 WRITE / 2 UPDATE / 3 DELETE | Each row lights as it is named |
| 19 | 1:26 | Every change is a new version, recorded in the transaction log. | Big overlay phrase over the dimmed history table | EVERY CHANGE = A NEW VERSION | Pops on 'new version' |
| 20 | 1:30 | Now time travel. Select from the table, version as of two. | SQL panel: the time travel query | SELECT * FROM products_demo VERSION AS OF 2 | Pill: TIME TRAVEL. The words VERSION AS OF 2 get a highlighter |
| 21 | 1:34 | All three rows, with the new banana price. That is the table as it was before the delete. | Same panel with the real three-row result | Three rows, bananas at 0.69. Label: Before the delete | Result fades in; label on 'before' |
| 22 | 1:40 | You can also use timestamp as of, with a date and time. | Code card | SELECT * FROM products_demo TIMESTAMP AS OF '2026-11-28 12:00' | Cut |
| 23 | 1:44 | Reading the past does not fix the present. For that, restore. | Black text card, the word in a green box | Read the past, or [restore] it | Colour wipe |
| 24 | 1:47 | Restore table products demo, to version as of two. | SQL panel: the RESTORE statement | RESTORE TABLE products_demo TO VERSION AS OF 2 | Statement types in |
| 25 | 1:50 | Select again. Three rows. The table is back. | SQL panel: SELECT with the real three-row result | Three rows. Label: It is back | Result fades in; label pops on 'back' |
| 26 | 1:53 | And look at the history. Restore did not erase anything. It added version four. | SQL panel: the real history table, five rows, version 4 lit | 4 RESTORE / 3 DELETE / 2 UPDATE / 1 WRITE / 0 CREATE TABLE | Row 4 lights on 'version four' |
| 27 | 1:58 | Now the table's folder. Parquet data files, and a folder called underscore delta log, with one JSON file for each version. | File tree card built from the real listing | products_demo/ part-....snappy.parquet (4 files) / _delta_log/ 00000000000000000000.json to 00000000000000000004.json | Data files first, then the log folder, one JSON line per beat |
| 28 | 2:06 | One last check. Describe detail. The format column says delta. | SQL panel: DESCRIBE DETAIL with the real result | format: delta | Highlighter on 'delta' |
| 29 | 2:10 | Back to the question. Wrong rows deleted. Which command? | Question card returns | Which command brings it back? | Cut |
| 30 | 2:13 | Restore table, to an earlier version. Answer B. | Same card, option B lit green | B RESTORE TABLE ... TO VERSION AS OF | Green box on 'B' |
| 31 | 2:17 | Describe history only shows you the versions. Vacuum removes old data files, which limits how far back you can travel. And undrop is for a dropped table, not deleted rows. | Same card, a short reason on D, C and A | D only shows versions / C removes old files / A for dropped tables | One reason per sentence |
| 32 | 2:28 | Three facts to remember. One: every write creates a new version. | Pill-header slide: REMEMBER | 1 Every write creates a new version | Tick 1 |
| 33 | 2:32 | Two: version as of reads the past. Restore changes the present. | Same slide | 2 VERSION AS OF reads the past. RESTORE changes the present | Tick 2 |
| 34 | 2:37 | Three: restore adds a version. History is never rewritten. | Same slide | 3 RESTORE adds a version | Tick 3 |
| 35 | 2:41 | Two quick questions. Pause after each one. | Black text card | Practice | Colour wipe |
| 36 | 2:44 | One. A table is at version three. You restore it to version two. What is the newest version now? | Question card with four options | A 2 / B 3 / C 4 / D 0 | Hold 4 seconds for the pause |
| 37 | 2:50 | Four. Restore is itself a new version. | Same card, C lit green | C 4 | Green box |
| 38 | 2:53 | Two. Which command lists every version of a table, and the operation that made it? | Question card with four options | A DESCRIBE DETAIL / B DESCRIBE HISTORY / C SHOW TABLES / D RESTORE TABLE | Hold 4 seconds for the pause |
| 39 | 2:59 | Describe history. | Same card, B lit green | B DESCRIBE HISTORY | Green box |
| 40 | 3:00 | That is Delta Lake: versions, time travel, and restore. The script is in the repo, linked below. | Three words as cards, then a resources card | Versions. Time travel. Restore. Then: Links in the description | One word per beat |
| 41 | 3:06 | Next episode: choosing compute. Serverless, all-purpose, jobs, or a SQL warehouse? Subscribe so you do not miss it. | End card with subscribe | Next: Episode 5, choosing compute | Subscribe pops on the word |

## First cut

Ep04_first_cut.mp4 (3:15) is on the Mac in Movies/Databricks DE Associate/Ep04/work. It has no placeholders. Still missing: the two practice pauses, music and the outro.

## Where the results come from

The demo ran on 28 November 2026 with PySpark 4.2.0 and delta-spark 4.4.1 in a Linux workspace. The statements, in order: CREATE TABLE (version 0), INSERT (1), UPDATE (2), DELETE (3), DESCRIBE HISTORY, SELECT ... VERSION AS OF 2, RESTORE TABLE ... TO VERSION AS OF 2 (4), DESCRIBE HISTORY, DESCRIBE DETAIL, then a listing of the table folder. The folder also holds .crc checksum files, one checkpoint file and _last_checkpoint; the file tree in row 27 leaves those out and says so on screen.

If you would rather show the Databricks SQL editor, record the same statements in Free Edition and swap the panels. Expect two differences there: the history has more columns (user, timestamp), and version 1 may be named differently.

## Decisions that are yours

1. Row 8 tells viewers the output is from open-source Delta Lake. Keep it unless you re-record in Databricks.
2. Row 22 shows TIMESTAMP AS OF with an example date. It was not run.
3. The practice pauses are not in the cut. Add 4 seconds after rows 36 and 38 if you want them.
