# Episode 2 narration script

**Working title:** Databricks Free Edition Setup and Your First Volume | Data Engineer Associate 2026 (Ep 2)

717 words. Recorded on 27 November 2026 in your cloned voice; the audio runs 4:21. One line is one shot in [edit-plan.md](edit-plan.md).

## 1. Cold open (0:00)

1. Here is an exam-style question.

2. A team receives raw JSON and CSV files every hour. The files must be governed by Unity Catalog before anything loads them into tables. Where should they land?

3. A managed table? A volume? A notebook folder? Or the SQL warehouse?

4. Hold your answer. In the next few minutes you will build it yourself.

5. This is episode two. We set up Databricks Free Edition, and we start FreshCart, the one project we use for the whole playlist.

## 2. Why it matters (0:28)

6. This episode maps to section one of the exam: the Databricks Intelligence Platform.

7. It is only six percent of your score. But every other section stands on it.

8. By the end you will have three things: a workspace, a place for raw files, and messy data to practise on.

## 3. Free Edition in 30 seconds (0:42)

9. First, what Free Edition is. Databricks describes it as a no-cost version for students, hobbyists, and anyone learning data and AI.

10. It replaced the old Community Edition.

11. It has limits. Compute is serverless only. You get one small SQL warehouse. And usage is capped by a daily quota.

12. Go over the quota, and compute stops for the rest of the day. Your data stays.

13. So we record in short sessions, and we never leave a stream running.

14. One more rule: Free Edition is not for commercial use.

## 4. Sign up and look around (1:09)

15. Let's sign up. Open the Free Edition page and choose a sign-up method: email, Google, or Microsoft.

16. Databricks creates a workspace for you. No cluster to configure, because everything here is serverless.

17. Take one minute to look around. You will live in four places: your workspace files, the catalog, the SQL editor, and jobs and pipelines.

## 5. Three-part names (1:30)

18. Now the idea the exam cares about. In Unity Catalog, every object has a three-part name.

19. Catalog, then schema, then the object itself.

20. The object can be a table, for rows and columns. Or a volume, for files.

21. Tables are for tabular data. Volumes are for everything that is not a table yet: CSV, JSON, images, PDFs.

22. Let's build one of each level. Open the SQL editor and run three statements.

23. Create a catalog called FreshCart. Create a schema called raw. Create a volume called landing.

24. If your workspace does not let you create a catalog, use the default one, and create the schema and volume inside it.

25. Every file in that volume now has a path that starts with slash Volumes, then the catalog, the schema, and the volume.

## 6. FreshCart data (2:15)

26. Time for data. FreshCart is a made-up online grocery store.

27. Open a notebook, paste the generator script from the repo, and run it.

28. Then call generate batch, with the volume path and batch number one.

29. Three folders appear: orders, customers, and products.

30. The orders file has two hundred and six lines for two hundred orders. Six are duplicates, on purpose.

31. Each order is JSON with a nested list of items. Customer emails are missing or in mixed case. And customer number one places about forty percent of all orders.

32. Every one of those problems is a future episode: deduplication, nested data, cleaning, and data skew.

33. Run the generator again with batch two whenever you need new files to arrive. That is how we will test incremental loading.

## 7. Two labs (3:07)

34. A quick reminder from episode one. Free Edition is the main lab. The laptop lab, with open-source Spark, covers what serverless cannot show, like the Spark UI.

## 8. Answer and exam points (3:18)

35. Back to the question. Where do governed raw files land?

36. In a volume. Answer B.

37. A managed table holds rows, not raw files. A notebook folder is not governed data storage. And a SQL warehouse is compute, not storage.

38. Three facts to remember. One: names have three levels. Catalog, schema, object.

39. Two: tables for tabular data, volumes for files.

40. Three: volume paths start with slash Volumes.

## 9. Practice (3:45)

41. Two quick questions. Pause after each one.

42. One. Which of these is a valid path to a file in a volume?

43. The first one. Slash Volumes, catalog, schema, volume, then the file path.

44. Two. You exceed the Free Edition daily quota. What happens?

45. Compute stops for the rest of the day, and your data stays.

## 10. Close (4:06)

46. That is the lab and the project. The SQL and the generator are in the repo, linked below.

47. Next episode: the platform architecture. Lakehouse, Delta Lake, and Unity Catalog in one diagram. Subscribe so you do not miss it.
