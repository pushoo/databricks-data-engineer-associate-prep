# Section 5: Implementing CI/CD (10%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Script material for video **P5**. Revises Ep 25-28. Original questions; verify against the docs before recording.

## Question 1

Which file at the root of a project defines a Declarative Automation Bundle?

- **A.** `bundle.json`
- **B.** `databricks.yml`
- **C.** `.databrickscfg`
- **D.** `pipeline.yaml`

<details>
<summary>Answer</summary>

**B.** `databricks.yml` holds the bundle name, its resources and its targets. `.databrickscfg` stores CLI connection profiles on your machine.

</details>

## Question 2

What is the usual order of Databricks CLI commands when shipping a bundle?

- **A.** `bundle deploy`, `bundle validate`, `bundle run`
- **B.** `bundle run`, `bundle deploy`, `bundle validate`
- **C.** `bundle validate`, `bundle run`, `bundle deploy`
- **D.** `bundle validate`, `bundle deploy`, `bundle run`

<details>
<summary>Answer</summary>

**D.** Validate checks the configuration, deploy creates or updates the resources in the workspace, and run starts a deployed job or pipeline.

</details>

## Question 3

One job must be deployed to dev and prod. The catalog name differs, and the schedule should be paused in dev. How is this done without duplicating code?

- **A.** Define a target for each environment and use variables and overrides
- **B.** Keep two repositories
- **C.** Keep two copies of the bundle file
- **D.** Deploy once and edit the job by hand in each workspace

<details>
<summary>Answer</summary>

**A.** Targets describe each environment, and variables and overrides supply the values that differ.

</details>

## Question 4

An engineer working in a Databricks Git folder has committed and pushed a feature branch. Where is the pull request opened and reviewed?

- **A.** In the notebook's revision history
- **B.** In the Lakeflow Jobs UI
- **C.** In the Git provider, such as GitHub
- **D.** In Catalog Explorer

<details>
<summary>Answer</summary>

**C.** Git folders handle branching, committing, pushing and pulling. Pull requests and reviews happen in the Git provider.

</details>

## Question 5

A GitHub Actions workflow deploys a bundle to production. Which identity should it use to authenticate to Databricks?

- **A.** An engineer's personal access token committed to the repository
- **B.** A service principal, with its credentials held in the CI system's secret store
- **C.** A workspace admin's username and password
- **D.** No authentication is needed for deployments

<details>
<summary>Answer</summary>

**B.** Automation should run as a service principal, not as a person, and secrets never belong in the repository.

</details>
