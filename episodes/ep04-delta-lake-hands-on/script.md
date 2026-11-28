# Episode 4 narration script

**Working title:** Delta Lake Hands-On: History, Time Travel and RESTORE | Data Engineer Associate 2026 (Ep 4)

514 words. Recorded on 28 November 2026 in your cloned voice; the audio runs 3:14. In the recording the SQL keywords are spoken as plain words (describe history, version as of two). One line is one shot in [edit-plan.md](edit-plan.md).

## 1. Cold open (0:00)

1. Here is an exam-style question.

2. Someone ran a delete on a Delta table and removed the wrong rows. Which command brings the table back?

3. Undrop table? Restore table, to an earlier version? Vacuum? Or describe history?

4. Hold your answer. In the next four minutes we will break a table on purpose, and fix it.

5. This is episode four: Delta Lake, hands-on.


## 2. Why it matters (0:21)

6. Last episode we said a Delta table is Parquet files plus a transaction log. Today you will see that log work.

7. It is still section one of the exam. And these commands come back in ingestion, transformation, and troubleshooting.


## 3. Create a table (0:35)

8. The outputs on screen come from open-source Delta Lake, running locally. The same commands work in Databricks.

9. Create a table called products demo, with three columns. On Databricks you can leave out using delta, because Delta is the default.

10. Insert three products: bananas, milk, and a sourdough loaf.

11. Select from it. Three rows.


## 4. Change it, then break it (0:56)

12. Now a price change. Update bananas to sixty-nine cents.

13. One row affected.

14. And now the mistake. Delete every product that costs more than four dollars.

15. Two rows gone. Only bananas are left.

16. In a plain Parquet folder, that data would be lost. In Delta, it is not.


## 5. The history (1:14)

17. Run describe history.

18. One row per version. Version zero, create table. Version one, the insert, which the log calls write. Version two, update. Version three, delete.

19. Every change is a new version, recorded in the transaction log.


## 6. Time travel (1:30)

20. Now time travel. Select from the table, version as of two.

21. All three rows, with the new banana price. That is the table as it was before the delete.

22. You can also use timestamp as of, with a date and time.


## 7. Restore (1:44)

23. Reading the past does not fix the present. For that, restore.

24. Restore table products demo, to version as of two.

25. Select again. Three rows. The table is back.

26. And look at the history. Restore did not erase anything. It added version four.

27. Now the table's folder. Parquet data files, and a folder called underscore delta log, with one JSON file for each version.

28. One last check. Describe detail. The format column says delta.


## 8. Answer and exam points (2:10)

29. Back to the question. Wrong rows deleted. Which command?

30. Restore table, to an earlier version. Answer B.

31. Describe history only shows you the versions. Vacuum removes old data files, which limits how far back you can travel. And undrop is for a dropped table, not deleted rows.

32. Three facts to remember. One: every write creates a new version.

33. Two: version as of reads the past. Restore changes the present.

34. Three: restore adds a version. History is never rewritten.


## 9. Practice (2:41)

35. Two quick questions. Pause after each one.

36. One. A table is at version three. You restore it to version two. What is the newest version now?

37. Four. Restore is itself a new version.

38. Two. Which command lists every version of a table, and the operation that made it?

39. Describe history.


## 10. Close (3:00)

40. That is Delta Lake: versions, time travel, and restore. The script is in the repo, linked below.

41. Next episode: choosing compute. Serverless, all-purpose, jobs, or a SQL warehouse? Subscribe so you do not miss it.
