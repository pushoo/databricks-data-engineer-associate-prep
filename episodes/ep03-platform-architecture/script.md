# Episode 3 narration script

**Working title:** Databricks Architecture in One Diagram: Lakehouse, Delta Lake, Unity Catalog | Data Engineer Associate 2026 (Ep 3)

666 words. Recorded on 28 November 2026 in your cloned voice; the audio runs 4:06. In the recording, ACID in lines 20 and 44 is spoken as one word, and USE CATALOG and USE SCHEMA in line 34 as plain words. One line is one shot in [edit-plan.md](edit-plan.md).

## 1. Cold open (0:00)

1. Here is an exam-style question.

2. A data engineer runs a notebook on serverless compute. Where does that compute run?

3. In the control plane? In the serverless compute plane, inside the Databricks account? In the customer's own cloud account? Or on the engineer's laptop?

4. Hold your answer. One diagram will settle it.

5. This is episode three: the Databricks platform architecture. The lakehouse, Delta Lake, and Unity Catalog.


## 2. Why it matters (0:24)

6. This is objective one of section one: the core components of the platform.

7. Section one is six percent of the exam. But these three ideas sit under every other question.


## 3. The lakehouse (0:33)

8. Start with the word lakehouse. A data lake stores any file cheaply, but gives you no guarantees.

9. A data warehouse gives you guarantees, but only for the tables you loaded into it.

10. A lakehouse combines the two: open files in cloud object storage, with warehouse-style tables on top.

11. On Databricks, three pieces make that work.


## 4. Control plane and compute plane (0:55)

12. Piece one: where things run. Databricks operates out of a control plane and a compute plane.

13. The control plane holds the backend services that Databricks manages, including the web application you log in to.

14. The compute plane is where your data is processed. And there are two kinds.

15. Serverless compute runs in a serverless compute plane, inside your Databricks account.

16. Classic compute runs in your own cloud account: your AWS, Azure, or Google Cloud network.

17. Free Edition is serverless only, so everything we run in this playlist uses the first kind.


## 5. Delta Lake (1:27)

18. Piece two: how tables are stored. Delta Lake.

19. A Delta table is Parquet data files, plus a transaction log.

20. That log is what gives you ACID transactions, table history, and time travel.

21. And Delta Lake is the default. Unless you say otherwise, every table you create on Databricks is a Delta table.

22. We will prove that hands-on in the next episode.


## 6. Unity Catalog (1:50)

23. Piece three: who can see what. Unity Catalog.

24. Unity Catalog is the governance layer: one place to manage permissions for tables, files, and models.

25. At the top is the metastore. Under it, three levels: catalog, schema, and then the object.

26. The objects are tables, views, volumes, functions, and models.

27. So a full name always has three parts. For the volume we built last time: FreshCart, dot, raw, dot, landing.

28. One more distinction the exam likes: managed or external.

29. With a managed table, Unity Catalog manages the files for you. Databricks recommends managed tables for most workloads.

30. With an external table, the files stay in a storage location that you manage. Unity Catalog governs access, but it does not control the files.


## 7. Demo: Catalog Explorer (2:41)

31. Let's see it in the workspace. Open Catalog in the sidebar.

32. Here is the catalog from episode two, its schema, and the volume with our raw files.

33. Click the catalog, then Permissions. A privilege granted on a catalog is inherited by everything inside it.

34. Now the SQL editor. Run USE CATALOG and USE SCHEMA, and short names resolve inside them.

35. Without them, write all three parts.


## 8. Answer and exam points (3:04)

36. Back to the question. Where does serverless compute run?

37. In the serverless compute plane, inside the Databricks account. Answer B.

38. The control plane manages; it does not process your data. And the customer's cloud account is where classic compute runs.

39. Three facts to remember. One: the control plane manages, the compute plane processes.

40. Two: Delta is Parquet plus a transaction log, and it is the default.

41. Three: catalog, schema, object. Three levels under one metastore.


## 9. Practice (3:32)

42. Two quick questions. Pause after each one.

43. One. What does Delta Lake add on top of Parquet files?

44. A transaction log. That is what makes ACID and time travel possible.

45. Two. Which of these is not a level in a three-part name: catalog, schema, workspace, or table?

46. Workspace. A workspace is where you work, not part of an object's name.


## 10. Close (3:54)

47. That is the platform in one diagram. The notes for this episode are in the repo, linked below.

48. Next episode: Delta Lake hands-on. We create a table, change it, and travel back in time. Subscribe so you do not miss it.
