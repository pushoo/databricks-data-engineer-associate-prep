# Section 4: Working with Lakeflow Jobs (16%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Script material for video **P4**. Revises Ep 21-24. Original questions; verify against the docs before recording.

## Question 1

A vendor delivers files at unpredictable times, several times a day. The job should start soon after files land and should not run when nothing is new. Which trigger fits?

- **A.** A schedule that runs every minute
- **B.** A manual trigger
- **C.** A file arrival trigger
- **D.** A table update trigger

<details>
<summary>Answer</summary>

**C.** A file arrival trigger starts the job when new files appear in the monitored location. A schedule runs whether or not there is new data.

</details>

## Question 2

A task that calls an external API sometimes fails with a timeout and succeeds when run again. What is the simplest fix?

- **A.** Configure retries on the task
- **B.** Use a larger cluster
- **C.** Add an if/else condition task
- **D.** Remove the task's dependencies

<details>
<summary>Answer</summary>

**A.** Retries handle transient failures without anyone stepping in.

</details>

## Question 3

The same notebook must run once for each of 12 regions, with the region passed in as a parameter. Which feature avoids creating 12 separate tasks by hand?

- **A.** An if/else condition task
- **B.** A table update trigger
- **C.** A repair run
- **D.** A for-each task

<details>
<summary>Answer</summary>

**D.** A for-each task runs a nested task once per item in a list and passes each item in as a parameter.

</details>

## Question 4

A job has six tasks. Tasks 1 to 4 succeed after two hours and task 5 fails. After fixing the bug, how should the engineer finish the run at the lowest cost?

- **A.** Click Run now to start the whole job again
- **B.** Use Repair run, which reruns the failed task and the tasks that depend on it
- **C.** Clone the job and run the clone
- **D.** Delete the run and wait for the next schedule

<details>
<summary>Answer</summary>

**B.** A repair run keeps the results of the tasks that succeeded and reruns only what failed and what comes after it.

</details>

## Question 5

A notification task should run only when something upstream has failed. Which "Run if" setting should it use?

- **A.** All succeeded
- **B.** None failed
- **C.** At least one failed
- **D.** All done

<details>
<summary>Answer</summary>

**C.** "At least one failed" runs the task only when an upstream dependency fails. "All done" would run it every time.

</details>
