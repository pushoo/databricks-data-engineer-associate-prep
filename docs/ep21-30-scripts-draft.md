# Ep 21 to 30: narration drafts

Drafts in the Ep 11 to 20 format. Text in square brackets, such as [N], is a number or result to fill in after recording. `---` marks a scene break.

## Ep 21: Your First Lakeflow Job

Here is an exam-style question.  
A job has four tasks. Ingest, then two transformations that do not depend on each other, then a report that needs both. How does Lakeflow Jobs run the two transformations?  
One after the other, in the order you created them? In parallel, once ingest succeeds? In parallel with ingest? Or only if you add a For each task?  
Hold your answer. We are going to build this job.  
This is episode twenty one: your first Lakeflow job.

---

Open Jobs and Pipelines, and create a job. Call it freshcart daily.  
The first task lands a new batch of orders. Type: notebook. The notebook is land batch, and we pass one parameter, batch ID.  
Compute is serverless. There is nothing to size.

---

Add a second task: the pipeline from episode seventeen. Type: pipeline. It depends on land batch, so it only starts when the new file is in the volume.  
Add a third task: a SQL file that reads the daily orders. It runs on the SQL warehouse.  
Add a fourth task: the FreshCart dashboard. A dashboard task refreshes its data after the run.  
Look at the graph. Each line is a dependency. This is the job's DAG, a directed acyclic graph. Arrows only go forward, and nothing loops back.

---

Now make the shape from the question. The SQL check and a second notebook, check orders, both depend only on the pipeline.  
Run the job.  
Land batch runs first. Then the pipeline. Then the two checks start at the same time. Lakeflow Jobs runs tasks in parallel whenever their dependencies allow it.  
The dashboard task waits for both checks. [run time and task times from the run].

---

Four task types you need for the exam. Notebook, for Python and SQL code. Pipeline, to run a declarative pipeline. SQL, for a query or a SQL file on a warehouse. And dashboard, to refresh a dashboard.  
Every task can depend on one task, several tasks, or none.

---

Back to the question. Ingest, then two independent transformations, then a report.  
The transformations run in parallel, once ingest succeeds. Answer B.  
Creation order means nothing. Tasks cannot start before the task they depend on. And For each is for looping one task over a list, which is next episode.  
Two quick questions. Pause after each one.  
One. Which task type runs a SQL query on a SQL warehouse?  
A SQL task.  
Two. A task has no dependencies. When does it start?  
As soon as the run starts.  
That is your first job: tasks, dependencies and the DAG. The notebooks are in the repo, linked below.  
Next episode: control flow. Retries, run if conditions, if else and for each. Subscribe so you do not miss it.

## Ep 22: Control Flow

Here is an exam-style question.  
A cleanup task must run after the load task, whether the load succeeded or failed. Which run if condition do you set on the cleanup task?  
All succeeded? At least one failed? All done? Or none failed?  
Hold your answer. We are going to try each one.  
This is episode twenty two: control flow in Lakeflow Jobs.

---

Start with retries. Sources fail for reasons that fix themselves. A file is still being written, or a connection drops.  
Land batch has a switch that makes it fail on the first attempt. Set retries to one, with a short wait between attempts.  
Run it. Attempt one fails. The task waits, then attempt two succeeds. The run is green, and the task shows two attempts.

---

Next, run if. By default a task runs only when all its dependencies succeeded.  
Add a cleanup task after the pipeline, and open run if dependencies. Six options.  
All succeeded is the default. At least one succeeded. None failed. All done. At least one failed. All failed.  
For cleanup, choose all done. It runs after its dependencies finish, whatever happened to them.  
Make land batch fail on purpose and run again. The pipeline is marked upstream failed. Cleanup still runs.

---

Now branching. Land batch sets a task value called new rows.  
Add an if else condition task. If new rows is greater than zero, run the pipeline. Otherwise, run a notebook that just says there is no new data.  
Run it twice. The first run lands a new batch, [N] rows, so the true branch runs. The second run lands the same batch again. New rows is zero, so the false branch runs and the pipeline is skipped.

---

Last, looping. A for each task runs one task once for every item in a list.  
The input is a list of batch IDs, four, five and six. The nested task is backfill batch. Set concurrency to one, so they run one at a time.  
Run it. Three iterations, each with its own batch ID.

---

Back to the question. Cleanup must run whether the load succeeded or failed.  
All done. Answer C.  
All succeeded skips it when the load fails. At least one failed skips it when the load succeeds. None failed also skips it after a failure.  
Two quick questions. Pause after each one.  
One. Which task type runs a nested task once per item in a list?  
For each.  
Two. Which task type chooses a branch from a boolean expression?  
If else condition.  
That is control flow: retries, run if, if else and for each. The notebooks are in the repo, linked below.  
Next episode: triggers. Scheduled, file arrival and table update. Subscribe so you do not miss it.

## Ep 23: Job Triggers

Here is an exam-style question.  
Orders files land in a volume at random times, sometimes ten a day, sometimes none. You want the Auto Loader job to run only when a new file arrives. Which trigger do you use?  
A schedule every five minutes? A file arrival trigger? A table update trigger? Or continuous mode?  
Hold your answer. We are going to set up each trigger on the same job.  
This is episode twenty three: job triggers.

---

A trigger decides when a job runs. Without one, it only runs when you click run now, or when another tool calls it.  
Open freshcart daily, and add a trigger.

---

First, scheduled. Every day at six in the morning, Toronto time. Simple and predictable, but it runs even when nothing is new, and new data waits until the next slot.

---

Second, file arrival. Point it at the landing volume, the orders folder.  
Databricks checks the location about once a minute. When a new file appears anywhere in that folder, the job starts.  
Land batch [N] by hand, and watch. [seconds] seconds later, a run starts. The trigger shows file arrival.

---

Third, table update. Point it at orders silver.  
When that table changes, by an insert, a merge or a delete, the job starts. You can watch several tables, and fire when any of them changes, or only when all of them have.  
This is how a gold job can follow the pipeline without a schedule.

---

So how do you choose? Time-based, when the business wants results at a fixed time, or the source has a fixed delivery time.  
Data-driven, when data arrives at unpredictable times. File arrival for files in storage. Table update for tables that another job or pipeline writes.  
Continuous is for jobs that must always be running. It restarts the job as soon as a run ends.

---

Back to the question. Files land at random times, and the job should run only when one arrives.  
A file arrival trigger. Answer B.  
A five-minute schedule runs all day, mostly for nothing. A table update trigger watches tables, not files. Continuous keeps compute busy even when nothing arrives.  
Two quick questions. Pause after each one.  
One. A gold job should run whenever the silver orders table changes. Which trigger?  
Table update.  
Two. Finance wants the report at seven every morning. Which trigger?  
Scheduled.  
That is triggers: scheduled, file arrival and table update. The notebooks are in the repo, linked below.  
Next episode: the whole FreshCart flow in one job, with parameters passed between tasks. Subscribe so you do not miss it.

## P4: Practice Questions, Lakeflow Jobs

Ten practice questions on Lakeflow Jobs, section four of the exam. Pause after each question, answer, then hear why.

---

One. A job has tasks A, B and C. B and C both depend only on A. When do B and C start?  
A, in creation order. B, in parallel, after A succeeds. C, at the same time as A. D, only on a schedule.  
Answer B. Tasks with the same finished dependencies run in parallel.

---

Two. An alert task must run only if the load task failed. Which run if condition?  
A, all done. B, none failed. C, at least one failed. D, all succeeded.  
Answer C. All done would also run after a success.

---

Three. A task reads from an API that sometimes times out for a few seconds. What is the simplest fix in the job?  
A, a retry on the task. B, a second job. C, a for each task. D, a continuous trigger.  
Answer A. Retries are for transient errors.

---

Four. You must run the same notebook for twelve store IDs, with each store ID as a parameter. Which task type?  
A, if else condition. B, for each. C, run job. D, twelve separate jobs.  
Answer B. For each runs a nested task once per item in a list.

---

Five. Downstream tasks should run only when the ingest task loaded new rows. What do you combine?  
A, a task value and an if else condition task. B, a job parameter and a schedule. C, a file arrival trigger and retries. D, two run if conditions.  
Answer A. Ingest sets the count as a task value, and the condition reads it.

---

Six. Partner files arrive in a volume at unpredictable times. Which trigger avoids running for nothing?  
A, scheduled every minute. B, continuous. C, file arrival. D, table update.  
Answer C.

---

Seven. A gold job should run when either of two silver tables changes. Which trigger?  
A, table update, set to any table. B, file arrival. C, scheduled. D, table update, set to all tables.  
Answer A. All tables would wait for both.

---

Eight. Which of these is not a task type for the exam's common tasks?  
A, notebook. B, pipeline. C, dashboard. D, cluster policy.  
Answer D. Cluster policies are not tasks.

---

Nine. The finance report must be ready at seven every morning, and the source loads by five. Which trigger?  
A, scheduled. B, file arrival. C, table update. D, continuous.  
Answer A. A fixed business time with a reliable source is a time-based case.

---

Ten. A job parameter batch ID is set to five. How does a notebook task read it?  
A, from a task value. B, as a widget with the same name. C, from the cluster configuration. D, it cannot.  
Answer B. Job parameters are passed to notebook tasks as widgets.

---

How many did you get? Eight or more, you are ready for section four. The questions are in the repo, linked below.  
Next: section five, CI/CD, starting with Git folders. Subscribe so you do not miss it.

## Ep 24: Orchestrate FreshCart End to End

Here is an exam-style question.  
A notebook task counts the new rows it loaded. The next task must skip its work when that count is zero. How should the first task pass the count along?  
Write it to a temporary table? Set a task value? Change a job parameter? Or print it in the output?  
Hold your answer. We are going to wire the whole FreshCart flow into one job.  
This is episode twenty four: orchestrating FreshCart end to end.

---

Two kinds of values move through a job.  
Job parameters come in from outside. You set them when the run starts, and every task can read them.  
Task values are set inside the run, by one task, for the tasks after it.

---

Open freshcart daily. Under job parameters, add batch ID, default four.  
In land batch, the notebook reads batch ID like any widget. Change it to five and run now. The run lands batch five.  
Parameters can also come from the run itself. Job dot start time, or job dot trigger dot type. They are called dynamic value references, and they are written in double curly braces.

---

Now task values. At the end of land batch, two lines. Set new rows, and set batch file.  
Check orders reads them with task values get, naming the task and the key. The output says [N] new rows in orders batch [N].  
The if else task reads the same value in its condition: tasks dot land batch dot values dot new rows, greater than zero.

---

Run the whole job once more, with batch six.  
Land batch writes [N] rows. The condition is true. The pipeline adds them to bronze and silver, and refreshes daily orders. The checks and the dashboard follow.  
[total run time]. One click, from a raw file to a refreshed dashboard.

---

Back to the question. One task must pass a count to the next.  
Set a task value. Answer B.  
A temporary table is heavy, and it disappears with the session that made it. Job parameters are set at the start of the run, not by a task. And nothing reads printed output.  
Two quick questions. Pause after each one.  
One. Where do you put a value that changes from run to run, like a batch ID?  
A job parameter.  
Two. How does a downstream task read a task value?  
Task values get, with the upstream task key and the value's key.  
That is FreshCart orchestrated end to end. Section four is done. The notebooks are in the repo, linked below.  
Next: practice questions on Lakeflow Jobs. Subscribe so you do not miss it.

## Ep 25: Git Folders

Here is an exam-style question.  
You change a notebook inside a Databricks Git folder and want your team to review it before it reaches main. What do you do?  
Commit straight to main? Create a branch, commit and push, then open a pull request? Export the notebook and email it? Or clone the Git folder?  
Hold your answer. We are going to do it.  
This is episode twenty five: Git folders.

---

Git folders used to be called Repos. A Git folder is a workspace folder that is linked to a remote repository, here on GitHub.  
First, connect GitHub. In settings, under linked accounts, add a Git credential.  
Then in the workspace, create a Git folder, and paste the URL of the FreshCart bundle demo repo.  
The files appear: the bundle file, the notebooks, and a readme. The Git folder is on the main branch.

---

Open the Git dialog. It shows the branch and the changes.  
Create a branch called add batch check. The folder switches to it.  
Open the build gold notebook and add one line: a count of the rows written.  
Back in the Git dialog, the change is listed. Write a commit message, then commit and push.

---

Now GitHub. The new branch is there, with your commit. Open a pull request into main.  
A reviewer reads the change, approves it, and merges it.  
Back in Databricks, switch the Git folder to main and pull. The merged change is there.

---

What you can do from the Git dialog: clone, create and switch branches, commit and push, pull, merge, and resolve conflicts.  
What you do in GitHub: pull requests, reviews, and branch protection. Deleting a branch is done in GitHub too.

---

Back to the question. Your team should review the change before it reaches main.  
Create a branch, commit and push, then open a pull request. Answer B.  
Committing to main skips the review. Exporting and emailing loses the history. Cloning again just gives you a second copy.  
Two quick questions. Pause after each one.  
One. What was the old name for Git folders?  
Repos.  
Two. Where do you open the pull request?  
In the Git provider, here GitHub.  
That is Git folders. The demo repo is linked below.  
Next episode: Declarative Automation Bundles. Subscribe so you do not miss it.

## Ep 26: Your First Bundle

Here is an exam-style question.  
Your team wants the FreshCart job, its notebooks and its settings defined in files, version controlled, and deployed the same way every time. What do you use?  
A Git folder on its own? Declarative Automation Bundles? A notebook that calls the Jobs API? Or job cloning in the UI?  
Hold your answer. We are going to build one.  
This is episode twenty six: Declarative Automation Bundles.

---

Bundles used to be called Databricks Asset Bundles. Same tool, same commands, new name.  
A bundle is a folder with one file at its root: databricks dot yml.

---

Open the FreshCart bundle demo. Databricks dot yml has three parts.  
Bundle: the name, freshcart bundle.  
Include: the resources folder, where the job lives.  
And targets. One called dev, the default.  
The job file describes freshcart daily: two tasks, land batch then build gold, a retry, and a schedule. The notebook paths point at the source folder.

---

Deploy from the workspace first. In the Git folder, open the bundle, choose the dev target, and click deploy.  
In Jobs and Pipelines, a new job appears, with your name in front: dev freshcart daily. Development mode adds that prefix, and pauses the schedule, so dev runs never collide with real ones.

---

Now the same thing from the terminal, with the Databricks CLI.  
Databricks bundle validate. It checks the files and prints a summary. [validate output]  
Databricks bundle deploy. It uploads the files and creates or updates the job.  
Databricks bundle run freshcart daily. The job runs, and the terminal shows the run link.  
Edit the retry count, deploy again, and the job updates. You never edit the job by hand.

---

Back to the question. Jobs, notebooks and settings defined in files, version controlled, deployed the same way every time.  
Declarative Automation Bundles. Answer B.  
A Git folder holds the code but does not create or update jobs. A notebook calling the API is code you have to maintain yourself. Cloning in the UI is manual.  
Two quick questions. Pause after each one.  
One. What is the one file every bundle must have at its root?  
Databricks dot yml.  
Two. Which command checks a bundle without deploying it?  
Databricks bundle validate.  
That is your first bundle. The demo repo is linked below.  
Next episode: one codebase for dev and prod, with variables and targets. Subscribe so you do not miss it.

## Ep 27: One Codebase, Dev and Prod

Here is an exam-style question.  
The same bundle must write to the dev schema in development and the prod schema in production. Where do you put the schema name?  
Hard-code it in each notebook? Keep two copies of the bundle? A bundle variable with a different value per target? Or a cluster setting?  
Hold your answer. We are going to deploy one bundle twice.  
This is episode twenty seven: one codebase, dev and prod.

---

Open databricks dot yml. Under variables, three: catalog, schema and batch ID. Each has a default. Schema defaults to dev.  
The job passes them on as job parameters, with dollar, curly brace, var dot schema.  
And build gold reads catalog and schema, and writes to catalog dot schema dot daily orders.

---

Now the targets. Dev uses development mode and the defaults.  
Prod uses production mode. It sets its own root path, and it overrides one variable: schema becomes prod.  
That override is the whole difference between the two environments. The code is the same.

---

Deploy dev, and run it. Daily orders appears in freshcart dot dev, [N] rows.  
Deploy with dash dash target prod, and run it. Daily orders appears in freshcart dot prod. Same rows, same code.  
In Jobs and Pipelines there are now two jobs. The dev one has your name in front and a paused schedule. The prod one has the plain name and an active schedule.

---

You can also set a variable from the command line, dash dash var, or from an environment variable. That is how a CI system passes values in.  
And test is just another target, between the two. Same files, its own values.

---

Back to the question. One bundle, the dev schema in development, the prod schema in production.  
A bundle variable with a different value per target. Answer C.  
Hard-coding means editing code to deploy. Two copies drift apart. A cluster setting is not where table names live.  
Two quick questions. Pause after each one.  
One. Which target mode prefixes resource names with your user name and pauses schedules?  
Development mode.  
Two. How do you deploy to production from the CLI?  
Databricks bundle deploy, dash dash target prod.  
That is one codebase across environments. The demo repo is linked below.  
Next episode: automate it. GitHub Actions validates on every pull request and deploys on merge. Subscribe so you do not miss it.

## Ep 28: CI/CD with GitHub Actions

Here is an exam-style question.  
Your GitHub workflow deploys a bundle to production. How should it sign in to Databricks?  
Put a personal access token in databricks dot yml? Put your password in the workflow file? Use workload identity federation for a service principal? Or commit a config file with the token?  
Hold your answer. We are going to set up the pipeline.  
This is episode twenty eight: CI/CD with GitHub Actions.

---

CI/CD means every change is checked automatically, and deployed automatically once it is approved.  
Two workflows. Validate runs on every pull request. Deploy runs when a change is merged into main.

---

Open validate dot yml. It runs on pull requests to main.  
The steps: check out the code, set up the Databricks CLI with the Databricks setup CLI action, then databricks bundle validate.  
Deploy dot yml is the same, but it runs on push to main, and it deploys to the prod target.

---

Now sign-in. Nothing secret goes in the repository.  
In Databricks, create a service principal. It is an identity for automation, not a person.  
Give it a federation policy that trusts GitHub, for this repository and this environment.  
In GitHub, store the workspace address as a secret, and the service principal's ID as a variable.  
The workflow asks GitHub for a short-lived token, and the CLI trades it for a Databricks token. No password is stored anywhere. [what Free Edition allowed]

---

Try it. On a branch, change the default batch ID and open a pull request.  
The validate check runs. Green.  
Merge it. The deploy workflow runs, and the prod job updates. [run time]  
Nobody ran a command by hand.

---

Back to the question. How should the workflow sign in?  
Workload identity federation for a service principal. Answer C.  
A token in databricks dot yml or in a committed file ends up in Git history, and anyone with the repo can use it. A password in a workflow file is the same problem, tied to a person.  
Two quick questions. Pause after each one.  
One. Which bundle command belongs in the pull request workflow?  
Databricks bundle validate.  
Two. Which identity should automation use?  
A service principal.  
That is CI/CD for bundles. Section five is done. The workflows are in the demo repo, linked below.  
Next: practice questions on CI/CD. Subscribe so you do not miss it.

## P5: Practice Questions, CI/CD

Ten practice questions on CI/CD, section five of the exam. Pause after each question, answer, then hear why.

---

One. Where do you create and switch branches for a Git folder?  
A, in the Git dialog of the Git folder. B, in the cluster settings. C, only on the command line. D, in Catalog Explorer.  
Answer A.

---

Two. You committed and pushed a branch from a Git folder. How does the change reach main?  
A, it merges automatically. B, open a pull request in the Git provider. C, export the notebook. D, restart the workspace.  
Answer B.

---

Three. Which file defines a Declarative Automation Bundle?  
A, bundle dot json. B, databricks dot yml at the root of the bundle. C, requirements dot txt. D, any YAML file in the workspace.  
Answer B.

---

Four. Declarative Automation Bundles were formerly called what?  
A, Databricks Repos. B, Databricks Asset Bundles. C, Delta Live Tables. D, Databricks Workflows.  
Answer B. Repos is the old name for Git folders. Delta Live Tables is the old name for declarative pipelines.

---

Five. The same job must use the dev schema in development and the prod schema in production. What do you use?  
A, a variable with a target override. B, two bundles. C, a cluster tag. D, a notebook widget default.  
Answer A.

---

Six. Which command checks a bundle's configuration without deploying anything?  
A, databricks bundle run. B, databricks bundle deploy. C, databricks bundle validate. D, databricks bundle destroy.  
Answer C.

---

Seven. In development mode, what happens to a deployed job?  
A, it is deleted after one run. B, its name is prefixed with the user's name and its schedule is paused. C, it runs on a bigger cluster. D, it cannot be run.  
Answer B.

---

Eight. A deploy workflow needs a database password at run time. Where should the password live?  
A, in databricks dot yml. B, in a secret store, such as a Databricks secret scope or the CI system's secrets. C, in the notebook. D, in the commit message.  
Answer B. Nothing secret goes into the repository.

---

Nine. Which identity should a CI/CD pipeline use to deploy?  
A, the lead engineer's account. B, a service principal. C, a shared user with a shared password. D, the workspace admin.  
Answer B.

---

Ten. Which command deploys a bundle to the prod target?  
A, databricks bundle deploy dash dash target prod. B, databricks deploy prod. C, databricks bundle run prod. D, databricks jobs create.  
Answer A.

---

How many did you get? Eight or more, you are ready for section five. The questions are in the repo, linked below.  
Next: section six, monitoring jobs. Subscribe so you do not miss it.

## Ep 29: Monitor Lakeflow Jobs

Here is an exam-style question.  
A nightly job usually takes about four minutes. Last night it took twelve. Using only the Jobs UI, how do you see whether this is a trend or a one-off?  
Read the driver logs? Compare the run's duration with earlier runs in the run history? Restart the warehouse? Or open the Spark UI?  
Hold your answer. We are going to read a job's history.  
This is episode twenty nine: monitoring Lakeflow Jobs.

---

Open freshcart daily, and the runs tab. It has run for [N] days.  
The top shows the matrix. Each column is a run. The top bar is the run's total duration, and under it one cell per task, coloured by status.  
Most bars are about the same height. One is three times taller. Hover it: [duration]. The land batch cell in that run took [time]. The others look normal.  
Below the matrix, the runs list. It goes back sixty days.

---

Open the slow run. The graph shows each task with its duration and status. Land batch is the long one, and everything after it waited.  
That is an upstream blocker: one slow task holds back every task that depends on it.  
You can also set an expected duration on the job. Runs that go over it are flagged, and you can get a notification.

---

Now a failure. One run is red.  
Open it. Land batch failed: source file is corrupt. The tasks after it are marked upstream failed. Cleanup ran, because its run if is all done.  
Fix the cause, and click repair run. The dialog lists only the failed and skipped tasks. Repair, and they run again. The tasks that already succeeded are not run again.  
A repair re-runs each task from the start. If a task half-wrote its output before failing, design it so a second run does not duplicate data.

---

One more status: timed out. Give a task a timeout, and if it runs longer, it is stopped and marked timed out.

---

Back to the question. Twelve minutes instead of four. A trend or a one-off?  
Compare with earlier runs in the run history. Answer B.  
Logs show one run, not the trend. Restarting a warehouse changes nothing about the history. And there is no Spark UI on serverless.  
Two quick questions. Pause after each one.  
One. A run failed at task three of five. What re-runs only the failed task and the ones after it?  
Repair run.  
Two. How long does the Jobs UI keep run history?  
Sixty days.  
That is monitoring jobs. The notebooks are in the repo, linked below.  
Next episode: reading the Spark UI. Skew, shuffle and spill. Subscribe so you do not miss it.

## Ep 30: Read the Spark UI

Here is an exam-style question.  
In the Spark UI, one stage has two hundred tasks. The median task reads 2 megabytes and takes one second. The slowest task reads 400 megabytes and takes three minutes. What is the most likely cause?  
Disk spill? Data skew? Too few executors? Or a broadcast join?  
Hold your answer. We are going to make each problem happen.  
This is episode thirty: reading the Spark UI.

---

Serverless has no Spark UI. So this one runs in the local lab, on open-source Spark, where the UI is at localhost 4040.

---

First, skew. Three million orders. Forty percent belong to one customer.  
Partition by customer, and one partition holds [N] rows. The other fifteen hold about [N] each.  
Join to customers, then open Stages, and the join stage. Summary metrics.  
Duration: median [N] milliseconds, max [N]. Shuffle read: median [N] megabytes, max [N].  
When the max is far above the median, a few tasks are doing most of the work. That is skew.

---

Second, shuffle. Shuffle is data moving between executors, for joins, group bys and sorts.  
The stage before the join wrote [N] megabytes of shuffle. The join stage read it back.  
Large shuffle write and read is normal for a join. It becomes a problem when it is far more than the data you need.

---

Third, spill. Six million rows sorted with very little memory, in four partitions.  
The sort stage shows spill memory [N] megabytes and spill disk [N] megabytes. The data did not fit, so Spark wrote part of it to disk and read it back. Slow.  
Run again with sixty four partitions. Each partition is smaller, it fits in memory, and spill is zero.

---

On Databricks serverless, look at the query profile instead. Open the query from query history. It shows each operator, the rows it produced, the time it took, and the bytes it spilled.

---

Back to the question. Median task two megabytes and one second, slowest task 400 megabytes and three minutes.  
Data skew. Answer B.  
Spill shows up as spill memory and spill disk, not as one huge task. More executors would not split one huge partition. And a broadcast join removes the shuffle on one side, it does not create one giant task.  
Two quick questions. Pause after each one.  
One. In stage metrics, what signals skew?  
A max far above the median.  
Two. A stage shows spill to disk. Name one fix.  
More, smaller partitions. Or more memory.  
That is the Spark UI. The lab scripts are in the repo, linked below.  
Next episode: liquid clustering and predictive optimization. Subscribe so you do not miss it.
