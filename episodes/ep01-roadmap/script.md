# Episode 1 narration script

**Working title:** Databricks Data Engineer Associate 2026: The Complete Free Roadmap (Why, Plan, Laptop Lab)

954 words. Recorded on 27 November 2026 in your cloned voice (ElevenLabs, Multilingual v2); the audio runs 6:03 and is on the Mac in Movies/Databricks DE Associate/Ep01/voice. One line is one shot in [edit-plan.md](edit-plan.md). The time after each heading is where that section starts in the audio.

In the recording, CI/CD in line 26 is spoken as the four letters. To change any line, re-voice only that line and splice it in.

## 1. Cold open (0:00)

1. Databricks just passed seven billion dollars in annual revenue run-rate.

2. And it is growing more than eighty percent a year.

3. The companies behind that number need people who can build data pipelines on it.

4. So is the Data Engineer Associate certificate worth two hundred dollars and eleven weeks of your evenings?

5. In this video: who should take it, what is on the twenty twenty-six exam, a five-step plan that needs no paid course, and a lab you can run on your own laptop today.

## 2. Why it matters (0:27)

6. First, the evidence. This is Databricks' own announcement from August.

7. More than a thousand customers now spend over a million dollars a year on the platform.

8. Open a job board, search for data engineer, and you will find listings that name this exact certificate.

9. Even Microsoft now runs its own Azure Databricks data engineer exam.

10. The skill is in demand. The certificate is how you prove it on paper.

## 3. Title and one quick thing (0:55)

11. This is episode one of a free, independent playlist that covers every objective of the twenty twenty-six exam. Let's build your roadmap.

12. One quick thing. Until December eighth, Databricks is running a learning festival. Finish four self-paced courses and you get fifty percent off the exam. The link is in the description. *(Optional line: cut it if the video goes out after 8 December 2026.)*

## 4. Is it for you? (1:14)

13. So who is this for? Take it if you are a data analyst or SQL developer moving into data engineering.

14. If your team is adopting Databricks.

15. Or if you are a student or career changer who wants a clear path with a deadline.

16. Who should skip it? If you already ship Databricks pipelines every day, you may get more from the Professional exam.

17. And one honest warning. A certificate alone will not get you hired. A certificate plus a project you can explain will.

18. That is why this whole playlist builds one project: an online grocery store called FreshCart.

## 5. The exam in 60 seconds (1:53)

19. Here is the exam in sixty seconds.

20. Forty-five scored multiple-choice questions.

21. Ninety minutes.

22. Two hundred US dollars, online from home or at a test centre.

23. No prerequisites, no coding task, and it is valid for two years.

24. The exam was rebuilt in May twenty twenty-six, and it now has seven sections.

25. Two of them are more than forty percent of your score: ingestion at twenty-one percent, and transformation at twenty-two.

26. Then Lakeflow Jobs, governance, CI/CD, troubleshooting, and the platform itself.

27. Be careful with older videos. Many of the most-watched courses were published before the rebuild, and they use names the exam has dropped.

28. Delta Live Tables is now Lakeflow Spark Declarative Pipelines. Workflows is now Lakeflow Jobs. Repos are now Git folders.

29. Learn the new names. I will say both in every episode.

## 6. The five-step plan (2:49)

30. So how do you prepare? Five steps.

31. Step one. Download the official exam guide. It lists every objective, so treat it as your checklist.

32. Step two. Take the self-paced Databricks Academy courses that the guide recommends.

33. Step three is the one most people skip. Build every topic with your own hands.

34. The questions are scenarios, and you cannot memorise your way through a scenario.

35. Step four. Explain it out loud. To a friend, a rubber duck, or a camera. If you cannot explain it, you do not know it yet.

36. That is why I am making this playlist. I sit this exam in February, and teaching it is how I am studying.

37. Step five. Practice questions written for the twenty twenty-six version, until you score eighty percent on two different tests.

38. And never use exam dumps. They break the certification rules, and they are often wrong.

39. Give it about eleven weeks of steady evenings. The week-by-week plan is free on GitHub, linked below.

## 7. Two free labs (3:48)

40. Now the hands-on part. You need two labs, and both are free.

41. Lab one is Databricks Free Edition: a real workspace in your browser, with no time limit.

42. We will build almost everything there. But it is serverless only, so a few exam topics cannot be shown. The Spark UI is one of them.

43. So lab two runs on your own laptop.

44. Let me be precise. You cannot install Databricks locally. What you can install are the open-source engines underneath it: Apache Spark and Delta Lake.

45. You need Python, Git, and Java seventeen or later.

46. Clone the repo from the description.

47. Generate the practice data. Three batches of FreshCart orders, messy on purpose: duplicates, nested JSON, missing emails.

48. Create a virtual environment and install one package. It brings PySpark and Delta Lake with it.

49. Now run a full bronze, silver, gold pipeline.

50. Bronze is the raw data, exactly as it arrived. Silver removes the duplicates and fixes the types. Gold answers a business question: revenue by category.

51. Six hundred and eighteen rows went in. Six hundred came out. Eighteen duplicates, gone.

52. That is the same clean-up logic you will write in Databricks, running on your laptop with no quota.

53. One more. This script runs a deliberately lopsided join and keeps Spark open.

54. Open localhost, port four-zero-four-zero, and there is the Spark UI.

55. Troubleshooting is a whole exam section, and reading this screen is part of it. Look at the stage summary: one task is doing far more work than the median. That is data skew.

56. We will take that apart in episode thirty.

57. What the laptop cannot do: Auto Loader, Lakeflow Jobs, and Unity Catalog permissions. Those exist only in Databricks, so we will do them in Free Edition.

## 8. Close (5:43)

58. So that is the roadmap. Know why you are doing it. Follow the five steps. Build in two free labs.

59. The plan, the tracker and every lab script are in the GitHub repo below.

60. Next episode: we set up Free Edition and build the first layer of FreshCart. Subscribe so you do not miss it, and tell me in the comments: when is your exam?
