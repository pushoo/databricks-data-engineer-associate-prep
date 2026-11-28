# Episode 5 narration script

**Working title:** Databricks Compute Explained: Serverless vs All-Purpose vs Jobs vs SQL Warehouse | Data Engineer Associate 2026 (Ep 5)

524 words. Recorded on 28 November 2026 in your cloned voice; the audio runs 3:33. One line is one shot in [edit-plan.md](edit-plan.md).

## 1. Cold open (0:00)

1. Here is an exam-style question.

2. A team runs a Python notebook as a scheduled job every night. It needs no special cluster settings. Which compute should run it?

3. An all-purpose cluster that stays on? Serverless compute for jobs? A SQL warehouse? Or a developer's laptop?

4. Hold your answer. By the end you will be able to pick compute for any workload.

5. This is episode five: choosing compute.


## 2. Why it matters (0:24)

6. This is objective two of section one: compute services, their characteristics, limitations and cost models.

7. And the exam asks it as scenarios. Here is a workload. Which compute fits?


## 3. Four kinds of compute (0:35)

8. There are four names to know.

9. One: serverless compute. Databricks manages the settings. It starts fast and scales automatically.

10. Databricks recommends it for most workloads: notebooks, jobs, and pipelines.

11. Two: all-purpose compute. A cluster you create, stop and restart yourself, used to analyze data in notebooks.

12. Three: jobs compute. The job scheduler creates it when a job starts, and it terminates when the job is complete.

13. You cannot restart it. The next run gets a new one.

14. Four: SQL warehouses. Compute built for SQL: queries, dashboards and BI tools.

15. They come in three types: serverless, pro and classic. Databricks recommends serverless.


## 4. The cost model (1:20)

16. Now the cost model, because the exam asks about it.

17. You pay for compute in Databricks Units, or DBUs, for as long as the compute is running.

18. An all-purpose cluster bills while it is on, even when no code is running. So set auto-termination.

19. Jobs compute stops when the job ends, so you do not pay for idle time. It is also priced lower than all-purpose compute.

20. And with serverless, there is no idle cluster to forget.


## 5. Three scenarios (1:50)

21. Three scenarios. Pick before I answer.

22. One. Analysts run dashboards and ad hoc SQL all day.

23. A SQL warehouse. Serverless if you have it.

24. Two. A nightly job needs a custom cluster setting that serverless does not offer.

25. Classic jobs compute.

26. Three. You need the RDD API, or the R language, in a notebook.

27. Classic all-purpose compute. Serverless does not support them.


## 6. In Free Edition (2:18)

28. What about our lab? Free Edition gives you serverless compute and one small SQL warehouse.

29. So in a notebook, the compute menu shows Serverless. In the SQL editor, it shows the warehouse.

30. You cannot create a classic cluster there. That is why we use the laptop lab for the Spark UI.


## 7. Answer and exam points (2:35)

31. Back to the question. A nightly Python notebook with no special settings.

32. Serverless compute for jobs. Answer B.

33. An all-purpose cluster is not optimized for automated work, and Databricks says to avoid it for jobs. A SQL warehouse is for SQL, not a Python notebook.

34. Three facts to remember. One: serverless first.

35. Two: jobs compute for automated runs, all-purpose for interactive work, SQL warehouses for SQL.

36. Three: jobs compute terminates when the job ends.


## 8. Practice (3:06)

37. Two quick questions. Pause after each one.

38. One. What happens to jobs compute when the job completes?

39. It terminates. And you cannot restart it.

40. Two. Which SQL warehouse type does Databricks recommend?

41. Serverless.


## 9. Close (3:22)

42. That is compute. Four names, one rule: serverless first, classic when you need control.

43. Next episode: practice questions for the whole platform section. Subscribe so you do not miss it.
