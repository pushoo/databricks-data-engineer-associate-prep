# Section 4: Working with Lakeflow Jobs (16%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Written guides](../articles/README.md)

Script material for video **P4**. Revises Ep 21-24. Original questions. Every answer explains why each wrong option is wrong, with a diagram or a real Databricks screenshot where it helps.

## Question 1

A vendor delivers files at unpredictable times, several times a day. The job should start soon after files land and should not run when nothing is new. Which trigger fits?

- **A.** A schedule that runs every minute
- **B.** A manual trigger
- **C.** A file arrival trigger
- **D.** A table update trigger

<details>
<summary>Answer</summary>

**C.** A file arrival trigger starts the job when new files appear in the monitored location. A schedule runs whether or not there is new data.

Why the others are wrong:

- **A.** Runs 1,440 times a day, mostly with nothing to do.
- **B.** Needs a person to watch for files.
- **D.** A table update trigger watches a table, not files landing in storage.

```mermaid
flowchart LR
  F["Vendor file lands<br/>in a volume"] --> W["File arrival trigger<br/>checks about once a minute"]
  W --> J["Job run starts"]
  style W fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![The run list: one run started By file arrival](images/p4-q1.jpeg)
*The run list: one run started By file arrival*

Review: [Ep 23](https://medium.com/p/c2761a0b32cb).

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

Why the others are wrong:

- **B.** A bigger cluster does not make a remote API respond faster.
- **C.** If/else branches on a value; it does not rerun a failure.
- **D.** Dependencies have nothing to do with a timeout.

![A failed run: land_batch was tried twice, once plus one retry, before the run failed](images/p4-q2.jpeg)
*A failed run: land_batch was tried twice, once plus one retry, before the run failed*

Review: [Ep 22](https://medium.com/p/137d1a5d75d7), [Ep 29](https://medium.com/p/cb4346e1258a).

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

Why the others are wrong:

- **A.** If/else picks one of two branches.
- **B.** A trigger decides when the job starts, not how many times a task runs.
- **C.** Repair reruns failed tasks after a failure.

```mermaid
flowchart LR
  L["inputs: 12 regions"] --> FE["For each task"]
  FE --> N1["notebook(region = east)"]
  FE --> N2["notebook(region = west)"]
  FE --> N3["... 12 runs"]
  style FE fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

Review: [Ep 22](https://medium.com/p/137d1a5d75d7).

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

Why the others are wrong:

- **A.** Reruns the two hours of tasks 1 to 4 that already succeeded.
- **C.** A clone also starts from the beginning.
- **D.** Waits a whole day and still reruns everything.

```mermaid
flowchart LR
  T1["Tasks 1-4<br/>succeeded"] --> T5["Task 5<br/>failed"]
  T5 --> T6["Task 6<br/>skipped"]
  R["Repair run"] -.->|reruns| T5
  R -.->|reruns| T6
  style R fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![The run matrix: the failed run stands out, then Repair run reruns only what failed](images/p4-q4.jpeg)
*The run matrix: the failed run stands out, then Repair run reruns only what failed*

Review: [Ep 29](https://medium.com/p/cb4346e1258a).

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

Why the others are wrong:

- **A.** Runs only when everything upstream succeeded: the opposite of what is needed.
- **B.** Runs when nothing failed.
- **D.** Runs every time, success or failure.

```mermaid
flowchart LR
  A["Upstream task"] -->|"failed"| N["notify<br/>Run if: At least one failed"]
  A -->|"succeeded"| S["notify is skipped"]
  style N fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![A job run graph: each task runs according to its dependencies and its Run if condition](images/p4-q5.jpeg)
*A job run graph: each task runs according to its dependencies and its Run if condition*

Review: [Ep 21](https://medium.com/p/6c7c47e6e600), [Ep 22](https://medium.com/p/137d1a5d75d7).

</details>
