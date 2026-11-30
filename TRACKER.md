# Tracker

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Eleven weeks from 23 November 2026 to the exam in early February 2027. Tick boxes as you go. The reasoning behind each step is in [PLAN.md](PLAN.md).

For every video, the loop is: **read, build, rebuild from blank, outline, record, edit, publish.** A video counts as done when it is published and its notebook is in `episodes/`.

## Deadline: 8 December 2026, 11:30 PM PST (50% exam voucher)

- [ ] Create a Customer Academy account at customer-academy.databricks.com
- [ ] Enroll through the links on the Advanced Learning Festival page
- [ ] Complete *Data Ingestion with Lakeflow Connect* (every component, including the intro)
- [ ] Complete *Deploy Workloads with Lakeflow Jobs*
- [ ] Complete *Build Data Pipelines with Lakeflow Spark Declarative Pipelines*
- [ ] Complete *DevOps Essentials for Data Engineering*
- [ ] Confirm all four show as complete (refresh the page if one is stuck on "in progress")
- [ ] Create a Webassessor account **with the same email**, name matching your photo ID

## Week 1: Nov 23-29. Setup

- [ ] Sign up for Databricks Free Edition
- [ ] Create a catalog, schema and volume for FreshCart
- [ ] Run the data generator into the volume (batches 1 and 2)
- [ ] Install the local lab and run all four scripts
- [ ] Install OBS Studio; record and delete a two-minute test
- [ ] Academy courses 1 and 2
- [ ] Make the repo public before Ep 1 goes out (the video sends viewers to it)
- [ ] Ep 1: The 2026 roadmap. Full cut v3 (6:05, all 60 rows) is rendered. Before publishing: accent check, music and outro, repo public, and the open points in [episodes/ep01-roadmap](episodes/ep01-roadmap/README.md)
- [ ] Ep 2: Free Edition setup and the FreshCart project. Script, edit plan and narration are ready in [episodes/ep02-free-edition](episodes/ep02-free-edition/README.md); it needs three screen recordings from Free Edition

## Week 2: Nov 30-Dec 6. Platform

- [ ] Academy courses 3 and 4
- [ ] Ep 3: Platform architecture. Edited with the Free Edition recording (Catalog Explorer). Ready to publish. See [episodes/ep03-platform-architecture](episodes/ep03-platform-architecture/README.md)
- [ ] Ep 4: Delta Lake hands-on. Edited with real Delta output. Ready to publish. See [episodes/ep04-delta-lake-hands-on](episodes/ep04-delta-lake-hands-on/README.md)
- [ ] Ep 5: Choosing compute. Edited with the Free Edition compute menus. Ready to publish. See [episodes/ep05-choosing-compute](episodes/ep05-choosing-compute/README.md)
- [ ] P1: Practice questions, Platform

## Week 3: Dec 7-13. Ingestion, part 1

- [ ] **Dec 8: all four Academy courses complete**
- [ ] Ep 6: Ingestion patterns. Edited, ready to publish. See [episodes/ep06-ingestion-patterns](episodes/ep06-ingestion-patterns/README.md)
- [ ] Ep 7: COPY INTO. Edited, ready to publish. See [episodes/ep07-copy-into](episodes/ep07-copy-into/README.md)
- [ ] Ep 8: Auto Loader basics. Edited, ready to publish (28 Nov: file detection modes segment added). See [episodes/ep08-auto-loader](episodes/ep08-auto-loader/README.md)
- [ ] Ep 9: Auto Loader schema enforcement and evolution. Edited, ready to publish. See [episodes/ep09-schema-evolution](episodes/ep09-schema-evolution/README.md)

## Week 4: Dec 14-20. Ingestion, part 2

- [ ] Before scripting Ep 11 to 20, read [docs/ep11-20-research.md](docs/ep11-20-research.md) (topic research, titles, must-include points)

- [ ] Dec 14: voucher email arrives; note its expiry date here: ______
- [ ] **Book the exam** for the week of Feb 1 (before the voucher expires)
- [ ] Ep 10: JSON and nested data. Edited, ready to publish. See [episodes/ep10-nested-json](episodes/ep10-nested-json/README.md)
- [ ] Ep 11: Lakeflow Connect. Edited, ready to publish. See [episodes/ep11-lakeflow-connect](episodes/ep11-lakeflow-connect/README.md)
- [ ] Ep 12: JDBC, ODBC, REST and choosing the right tool. Edited, ready to publish. See [episodes/ep12-jdbc-rest-choose](episodes/ep12-jdbc-rest-choose/README.md)
- [ ] P2: Practice questions, Ingestion

## Week 5: Dec 21-27. Transformation, part 1

- [ ] Ep 13: Bronze to silver. Edited, ready to publish. See [episodes/ep13-bronze-to-silver](episodes/ep13-bronze-to-silver/README.md)
- [ ] Ep 14: Columns, rows and arrays. Edited, ready to publish. See [episodes/ep14-columns-rows-arrays](episodes/ep14-columns-rows-arrays/README.md)
- [ ] Ep 15: Joins and unions. Edited, ready to publish. See [episodes/ep15-joins-unions](episodes/ep15-joins-unions/README.md)
- [ ] Ep 16: Deduplication and aggregation. Edited, ready to publish. See [episodes/ep16-dedup-aggregate](episodes/ep16-dedup-aggregate/README.md)

## Week 6: Dec 28-Jan 3. Transformation, part 2

- [ ] Ep 17: Lakeflow Spark Declarative Pipelines. Edited, ready to publish. See [episodes/ep17-declarative-pipelines](episodes/ep17-declarative-pipelines/README.md)
- [ ] Ep 18: Gold layer objects. Edited, ready to publish. See [episodes/ep18-gold-objects](episodes/ep18-gold-objects/README.md)
- [ ] Ep 19: Data quality checks. Edited, ready to publish. See [episodes/ep19-data-quality](episodes/ep19-data-quality/README.md)
- [ ] Ep 20: Spark tuning parameters. Edited, ready to publish. See [episodes/ep20-spark-settings](episodes/ep20-spark-settings/README.md)
- [ ] P3: Practice questions, Transformation

## Week 7: Jan 4-10. Lakeflow Jobs

- [ ] Test first: does a file-arrival trigger work on a managed volume in Free Edition?
- [ ] Before scripting Ep 21 to 30, read [docs/ep21-30-research.md](docs/ep21-30-research.md) (exam objectives, Free Edition checks, titles)
- [ ] Ep 21: Your first job
- [ ] Ep 22: Control flow
- [ ] Ep 23: Triggers
- [ ] Ep 24: Orchestrating FreshCart end to end
- [ ] P4: Practice questions, Lakeflow Jobs

## Week 8: Jan 11-17. CI/CD

- [ ] Test first: Git folder connects to GitHub; `databricks auth login` and `bundle deploy` work against Free Edition
- [ ] Ep 25: Git folders
- [ ] Ep 26: Declarative Automation Bundles, part 1
- [ ] Ep 27: DABs part 2, dev/test/prod
- [ ] Ep 28: Automated CI/CD
- [ ] P5: Practice questions, CI/CD

## Week 9: Jan 18-24. Troubleshooting and optimization

- [ ] Ep 29: Monitoring jobs and pipelines
- [ ] Ep 30: Reading the Spark UI (local lab)
- [ ] Ep 31: Liquid Clustering and predictive optimization
- [ ] Ep 32: Debugging failures
- [ ] P6: Practice questions, Troubleshooting

## Week 10: Jan 25-31. Governance

- [ ] Test first: groups, service principals, row filters, column masks and ABAC in Free Edition
- [ ] Re-read the exam guide and note anything that changed
- [ ] Ep 33: Managed vs external tables
- [ ] Ep 34: GRANT, REVOKE, DENY
- [ ] Ep 35: Row filters and column masks
- [ ] Ep 36: ABAC policies
- [ ] P7: Practice questions, Governance

## Week 11: Feb 1-7. Exam

- [ ] Ep 37: The 10 official sample-question topics
- [ ] Ep 38: Full mock exam and strategy
- [ ] Run the Kryterion system check on the exam computer and network
- [ ] Ready-to-book checklist below is all ticked
- [ ] **Sit the exam**
- [ ] Ep 39: Exam day at home (the experience, never the questions)

## Ready for the exam

- [ ] Every lab rebuilt from a blank notebook without notes
- [ ] All sample questions in the exam guide answered correctly, with the reason each wrong option is wrong
- [ ] 80% or better on two different practice tests written for the May 2026 version
- [ ] Each of the 7 sections explained out loud in two minutes without notes
- [ ] Exam guide re-read within the last two weeks

## Scores

| Date | Test | Score | Weakest section |
|---|---|---|---|
| | | | |
