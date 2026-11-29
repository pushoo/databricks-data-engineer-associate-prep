# Episodes 21 to 30: research and plan

Checked 29 November 2026. View counts are what YouTube showed that day. This page follows [ep11-20-research.md](ep11-20-research.md) and covers the next block of the playlist: all of Section 4 (Lakeflow Jobs, 16%), all of Section 5 (CI/CD, 10%), the first two Section 6 episodes (Troubleshooting, Monitoring and Optimization, 10%), and the practice videos P4 and P5.

## Method

1. Read the Section 4, 5 and 6 objectives in the current exam guide (published 4 May 2026, updated 6 August 2026) and matched each one to an episode.
2. Read the Databricks documentation for every feature the episodes will show, to get current names and behaviour.
3. Checked what Free Edition allows, because every demo has to run there.
4. Ran one YouTube search per topic with the words a learner would type and recorded the top results (views, age, length).

## What the exam guide asks for

| Section | Objective, in short | Episode |
|---|---|---|
| 4 | Configure notebook, SQL query, dashboard and pipeline tasks and their dependencies in the job's task graph | 21 |
| 4 | Control flow: retries, conditional tasks (branching) and loops | 22 |
| 4 | Schedules and trigger types: scheduled, file arrival, table update | 23 |
| 4 | Choose time-based or data-driven triggers from data availability and dependencies | 23, 24 |
| 5 | Work in Git folders from the UI: create and switch branches, commit, push, open a pull request | 25 |
| 5 | Deploy Declarative Automation Bundles (formerly Databricks Asset Bundles) to package and promote jobs and pipelines | 26 |
| 5 | Environment-specific configuration with bundle variables and target overrides across dev, test and prod | 27 |
| 5 | Use the Databricks CLI to validate, deploy and manage bundles in automated CI/CD | 26, 28 |
| 6 | Compare current run times with the historical baseline in the job run history | 29 |
| 6 | Monitor health in the Jobs UI: statuses, the task graph, upstream blockers, run times and failure rates | 29 |
| 6 | Read stage-level Spark UI metrics to spot skew, shuffle and spill | 30 |
| 6 | Liquid clustering and predictive optimization; startup failures, library conflicts and out-of-memory errors | 31 and 32 (next block) |

The exam guide's sample questions for these sections cover a file arrival trigger for an Auto Loader job, bundles for deploying jobs and pipelines, keeping a database password out of a bundle, Spark UI metrics for skew and shuffle, and a timed-out task in the Jobs UI. Each of these gets a scene in the episodes below.

## Facts checked in the documentation

**Run if conditions (Ep 22).** A task with dependencies can run on: all succeeded (the default), at least one succeeded, none failed, all done, at least one failed, or all failed. A skipped (excluded) upstream task counts as successful when these are evaluated.

**Control flow tasks (Ep 22).** The If/else condition task branches on a boolean expression, for example on a task value set upstream. The For each task runs a nested task once per item in an input array, which can be static or built at run time. Retries set how many times a failed task is re-run. Continuous jobs retry automatically with exponential backoff.

**Triggers (Ep 23).** The trigger types are scheduled, table update, file arrival, model update, upstream job completion and continuous. File arrival checks for new files about once a minute. It can watch a volume or a subpath, it looks recursively, and it costs nothing beyond the storage listing. Without file events, the location can hold at most 10,000 files and a workspace can have up to 50 file arrival jobs. A table update trigger can fire when any or all of the watched tables change, with an optional wait after the last change. The run-as user needs SELECT on the tables, or the trigger never fires.

**Repair (Ep 29).** A repair re-runs only the failed and skipped tasks and the tasks that depend on them, from the beginning of each task. Lakeflow Jobs does not make tasks idempotent, so a task that half-wrote its output before failing can duplicate data. Repair needs a job with two or more tasks. A single-task job is re-run with Run now. After a repair, the run's duration spans every attempt. Run history is kept for 60 days. The `system.lakeflow` tables hold longer history for baselines.

**Bundles (Ep 26 to 28).** The new name is Declarative Automation Bundles. The rename does not break anything: the `databricks bundle` commands and existing `databricks.yml` files stay the same. A bundle has exactly one `databricks.yml` at its root, with `bundle.name` and at least one target. `variables` hold per-environment values and `targets` override them. Bundles can also be created and deployed from a Git folder in the workspace UI (Public Preview), with no local CLI. The UI cannot deploy to another workspace, so cross-workspace promotion goes through the CLI in CI/CD.

**CI/CD (Ep 28).** Databricks publishes a `databricks/setup-cli` GitHub Action. The recommended authentication is workload identity federation: the runner gets a short-lived OIDC token for a service principal, and no secret is stored in the repository. A service principal token stored as a GitHub secret also works, but the docs point to federation instead.

**Liquid clustering (Ep 31, next block).** `CLUSTER BY (cols)` replaces partitioning and ZORDER. `CLUSTER BY AUTO` lets predictive optimization choose the keys on Unity Catalog managed tables. Changed keys apply to new data after `OPTIMIZE`.

## Free Edition: what to test before recording

| Need | Status | Plan |
|---|---|---|
| Multi-task jobs | Supported, with at most 5 concurrent job tasks per account | Keep each demo job at 5 tasks or fewer running at once. The For each task should use a concurrency of 1 or 2 |
| File arrival trigger on our managed volume | The docs describe volumes and external locations. Free Edition has managed storage only | Test on `/Volumes/freshcart/raw/landing/orders/` first. If it is refused, record the trigger setup and show a scheduled trigger running instead |
| Table update trigger | Should work on Unity Catalog managed tables | Trigger a gold refresh job from `freshcart.silver.orders` |
| Git folders with GitHub | Expected to work with a GitHub personal access token | Use a separate public demo repo, not this one, so nothing private appears on screen |
| Bundles in the workspace UI | Public Preview | Primary path for Ep 26. Show `databricks.yml` and Deploy from the Git folder |
| Databricks CLI | Runs on the Mac with OAuth login | Ep 26 and 27 terminal scenes. Blur the workspace URL and the email in every terminal frame |
| GitHub Actions to Free Edition | Needs a service principal (federation) or a token secret | Try federation first. Fall back to a token stored as a repository secret, and say on screen which one the docs recommend |
| Spark UI | Not available on serverless | Ep 30 uses the local lab for the Spark UI, then the query profile on serverless |

### Results of the prerequisite tests (29 Nov 2026, Free Edition, SDK notebook `prep_ep21_30`)

| Test | Result |
|---|---|
| Control flow job: retry, If/else on a job parameter, For each over 2 items, cleanup with Run if "All done" | Passed. Run succeeded, the "true" branch was excluded when n = 0, the loop and the cleanup ran |
| SQL file task on the Serverless Starter Warehouse | Passed |
| File arrival trigger on a managed volume | Passed. The job fired with trigger type FILE_ARRIVAL within a few minutes of the file landing |
| Table update trigger on a managed table | Passed. Fired with trigger type TABLE after one insert |
| Dashboard for the Ep 21 dashboard task | Created and published: "FreshCart daily orders" (orders per day by status, from `freshcart.pipeline.daily_orders`) |
| Git credential for GitHub | Not linked yet. Needed for Ep 25 |
| Service principals | None visible yet. Needed for Ep 28 federation, otherwise fall back to a token secret |
| Clean-up | All `zz_test_*` jobs, the test table and the test volume were removed |

The job notebooks for Ep 21 to 24 are in `episodes/ep21-24-jobs/`. The bundle demo for Ep 25 to 28 is the separate repo `pushoo/freshcart-bundle-demo` (private until publishing; its workflows sit in `ci/` until Ep 28 so Actions does not run early). The spill lab for Ep 30 is `local-lab/05_spark_ui_spill.py` (4 partitions spilled about 600 MB from memory and 505 MB to disk; 64 partitions, no spill).

## Topic by topic

| Ep | Topic | What already exists (views, age, length) | Gap we can fill |
|---|---|---|---|
| 21 | First job: tasks and the DAG | Ansh Lamba, Lakeflow Jobs full course 53K (1y, 2:36:35); The Data Master 9.9K (5mo, 28 min) and 2.2K (1mo, 27 min); Databricks official 3.9K (1y, 7 min) | Everything is long or a general tour. Nothing builds the FreshCart medallion as notebook, pipeline, SQL and dashboard tasks in under 10 minutes and maps each one to the exam objective |
| 22 | Control flow | Ease With Data 51K (2y, 25 min, pre-rename UI); Apostolos Athanasiou 2.4K (1y, 18 min); a For each tutorial 499 (3mo, 22 min) | Retries, Run if, If/else and For each in one short episode on the current UI. A table of the six Run if options, since the exam likes "which task runs when B fails" |
| 23 | Triggers | Apostolos Athanasiou file arrival 4.3K (1y, 20 min); CloudFitness 2.8K (1y, 11 min); table update triggers are almost uncovered (under 1K views each) | Scheduled vs file arrival vs table update on the same job, with a decision table for time-based vs data-driven. This also answers the "how do I load automatically when a file lands" comments noted in the Ep 11 to 20 research |
| 24 | Orchestrating FreshCart end to end | Ease With Data, orchestrating notebook jobs 35K (2y, 14 min); DataBeli end-to-end job 13K (11mo, 29 min) | Job parameters and task values passed between tasks, driving the real FreshCart pipeline from generator to gold |
| P4 | Practice questions: Lakeflow Jobs | A new channel posted "Databricks exam scenarios: Run if, file arrival..." 6 days ago (9 min, 3 views) | Competition is starting. Ours are original, explained and timed to the May 2026 guide |
| 25 | Git folders | Ease With Data 30K (1y, 13 min); a "Repos explained" video 17K (1y, 19 min); several 10K how-tos | Most still say "Repos". Show branch, commit, push and pull request in the current UI, and say "formerly Repos" once |
| 26 | Bundles, part 1 | Ansh Lamba full course 92K (1y, 2:43:31); Ease With Data 53K (1y, 49 min); Cloud Native Consulting 12K (1y, 16 min); The Data Master 7.3K (2mo, 16 min). Under the new name: Raja's Data Engineering 5.3K (4mo, 19 min), CK Data Tech 2K (2mo, 37 min) | Only a handful of videos use the new name, which is the name on the exam. A 10-minute first bundle, deployed from the workspace UI and the CLI |
| 27 | Bundles, part 2: dev, test and prod | Few focused videos: inceptez 908 (9mo, 1:26:37), a part 2 practical 498 (3mo, 14 min) | Variables and target overrides deploying one codebase to a dev and a prod schema. Directly on the exam and almost uncovered |
| 28 | Automated CI/CD | Databricks official, advanced bundles 20K (1y, 41 min); Apostolos Athanasiou 3K (1y, 21 min); Architect Mindset 1.7K (2mo, 12 min) | A short workflow that validates on pull request and deploys on merge, with no secret in the repo. Matches the exam sample question on keeping a password out of a bundle |
| P5 | Practice questions: CI/CD | None found | First mover |
| 29 | Monitoring jobs | Almost nothing current: "Debugging failed workflows" 4K (1y, 4 min). Search results drift to Spark UI videos | Run history matrix vs baseline, the task graph, failure rates, a timed-out task, and a repair run that only re-runs what failed |
| 30 | Spark UI: skew, shuffle, spill | Salting technique 37K (2y, 21 min); "Understanding Spark UI in depth" 33K (1y, 19 min); Data Architect Studio 24K (1y, 13 min). Serverless query profile videos are all under 400 views | Read the three exam metrics on a skewed FreshCart join in the local lab, then find the same signals in the serverless query profile |

## The plan for Episodes 21 to 30

| Ep | Working title | Length | Core demo |
|---|---|---|---|
| 21 | Your First Lakeflow Job: Tasks and the DAG | 6 to 8 min | Generator notebook, then the Ep 17 pipeline, then a SQL query task and a dashboard task. Fan-out and fan-in in the graph |
| 22 | Lakeflow Jobs Control Flow: Retries, Run if, If/else, For each | 7 to 9 min | A task that fails once and passes on retry. A cleanup task with "All done". If/else on a task value (new rows > 0). For each over three batch IDs |
| 23 | Job Triggers: Scheduled vs File Arrival vs Table Update | 6 to 8 min | Same job, three triggers. Drop a file into the landing volume and watch the run start |
| 24 | Orchestrate FreshCart End to End: Parameters and Task Values | 6 to 8 min | Job parameter `batch_id`, a task value read by the next task, one run from raw files to gold |
| P4 | Practice Questions: Lakeflow Jobs | 8 to 10 min | 10 original questions |
| 25 | Databricks Git Folders: Branch, Commit, Pull Request | 5 to 7 min | Demo repo: branch, edit a notebook, commit and push, open a PR on GitHub |
| 26 | Declarative Automation Bundles (formerly DABs): Your First Bundle | 8 to 10 min | `databricks.yml` line by line. Deploy from the workspace UI, then `bundle validate`, `deploy` and `run` from the CLI |
| 27 | One Codebase, Dev and Prod: Bundle Variables and Targets | 6 to 8 min | Variable `catalog_schema` with dev and prod overrides. Deploy twice and compare the two jobs |
| 28 | CI/CD with GitHub Actions and Bundles | 7 to 9 min | Validate on pull request, deploy on merge, no secret in the repo |
| P5 | Practice Questions: CI/CD | 6 to 8 min | 8 to 10 original questions |
| 29 | Monitor Lakeflow Jobs: Run History, Baselines, Repair | 6 to 8 min | Ten runs of the Ep 24 job, one slow and one failed. Compare with the baseline, repair the failed task |
| 30 | Read the Spark UI: Skew, Shuffle and Spill | 7 to 9 min | Local lab skewed join (from `local-lab/03_spark_ui_skew.py`), stage metrics, then the serverless query profile |

Every episode keeps the format of Ep 1 to 20: exam question first, hands-on build in Free Edition, answer with why each wrong option is wrong, two quick questions, notebook and captions in the repo.

## Recording notes

- **Privacy:** jobs show "Run as", "Owner" and "Creator" with the email (seen in Ep 17), and terminals print the workspace URL. Pick camera framing that avoids those panels, or cover them in the edit from the first cut.
- **Separate repo:** Ep 25 to 28 need a GitHub repo on screen. Use a new public demo repo (for example `freshcart-bundle-demo`) so this repo's history and settings never appear.
- **Quota:** Free Edition allows 5 concurrent job tasks. Run the Ep 29 history (about ten runs) the day before recording so the matrix view has data.
- **VS Code (Ep 26 to 28), set up 29 Nov 2026:** `freshcart-bundle-demo` is cloned on the Mac and open in VS Code, signed in through the Databricks extension (target `dev`, saved profile). The extension's built-in Databricks CLI 1.27.0 runs in the VS Code terminal, so no separate install is needed. The workspace host lives in `local/workspace.yml`, which Git ignores; `databricks.yml` includes `local/*.yml`. Recording fonts are set in a local `.vscode/settings.json`. Keep the "Target" row in the Databricks panel collapsed, because it shows the host.
- **Names:** say "Lakeflow Jobs (formerly Workflows)", "Git folders (formerly Repos)" and "Declarative Automation Bundles (formerly Databricks Asset Bundles)" once each, because most existing videos and comments use the old names.

## Sources

- [Exam guide, August 2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Associate-Exam-Guide-August-2026.pdf)
- [Control the flow of tasks within Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/control-flow.html)
- [Configure task dependencies (Run if)](https://docs.databricks.com/jobs/run-if)
- [Job schedules and triggers](https://docs.databricks.com/jobs/triggers)
- [Trigger jobs when new files arrive](https://docs.databricks.com/jobs/file-arrival-triggers)
- [Trigger jobs when source tables are updated](https://docs.databricks.com/aws/en/jobs/trigger-table-update)
- [Troubleshoot and repair job failures](https://docs.databricks.com/aws/en/jobs/repair-job-failures)
- [Monitor job runs](https://docs.databricks.com/aws/en/jobs/monitor-job-runs)
- [Declarative Automation Bundles FAQ (rename)](https://docs.databricks.com/aws/en/dev-tools/bundles/faqs)
- [Bundle configuration](https://docs.databricks.com/en/dev-tools/bundles/settings.html)
- [Bundles in the workspace](https://docs.databricks.com/dev-tools/bundles/workspace)
- [GitHub Actions for Databricks](https://docs.databricks.com/dev-tools/ci-cd/github)
- [Use liquid clustering for tables](https://docs.databricks.com/aws/en/tables/clustering)
- [Free Edition limitations](https://docs.azure.cn/en-us/databricks/getting-started/free-edition-limitations)
