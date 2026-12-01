# Section 5: Implementing CI/CD (10%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Written guides](../articles/README.md)

Script material for video **P5**. Revises Ep 25-28. Original questions. Every answer explains why each wrong option is wrong, with a diagram or a real Databricks screenshot where it helps.

## Question 1

Which file at the root of a project defines a Declarative Automation Bundle?

- **A.** `bundle.json`
- **B.** `databricks.yml`
- **C.** `.databrickscfg`
- **D.** `pipeline.yaml`

<details>
<summary>Answer</summary>

**B.** `databricks.yml` holds the bundle name, its resources and its targets. `.databrickscfg` stores CLI connection profiles on your machine.

Why the others are wrong:

- **A.** Not a bundle file name.
- **C.** `.databrickscfg` holds CLI connection profiles on your machine.
- **D.** Not a bundle file name; pipelines are resources inside `databricks.yml` or files it includes.

![databricks.yml in the demo repo: variables and dev/prod targets](images/p5-q1.jpeg)
*databricks.yml in the demo repo: variables and dev/prod targets*

Review: [Ep 26](https://medium.com/p/cbec4992cb0f), [Ep 27](https://medium.com/p/767cef120b88).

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

Why the others are wrong:

- **A.** Deploying before validating can push a broken configuration.
- **B.** You cannot run what has not been deployed.
- **C.** Same problem: run before deploy.

```mermaid
flowchart LR
  V["bundle validate<br/>check the config"] --> D["bundle deploy<br/>create or update resources"] --> R["bundle run<br/>start the job"]
  style V fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![The dev job after bundle deploy: managed by the bundle, with the dev prefix and the schedule paused](images/p5-q2.jpeg)
*The dev job after bundle deploy: managed by the bundle, with the dev prefix and the schedule paused*

Review: [Ep 26](https://medium.com/p/cbec4992cb0f).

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

Why the others are wrong:

- **B.** Two repositories drift apart.
- **C.** Two copies of the bundle file drift apart.
- **D.** Manual edits are overwritten on the next deploy and are not reviewed.

```mermaid
flowchart LR
  B["One bundle"] --> Dv["target dev<br/>schema = dev, schedule paused"]
  B --> P["target prod<br/>schema = prod, schedule on"]
  style B fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![Jobs after both deploys: the same job in dev and in prod](images/p5-q3.jpeg)
*Jobs after both deploys: the same job in dev and in prod*

Review: [Ep 27](https://medium.com/p/767cef120b88).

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

Why the others are wrong:

- **A.** Revision history is for one notebook, with no review step.
- **B.** The Jobs UI runs code; it does not review it.
- **D.** Catalog Explorer is for data objects.

![The pull request on GitHub: the change is reviewed in the Git provider](images/p5-q4.jpeg)
*The pull request on GitHub: the change is reviewed in the Git provider*

Review: [Ep 25](https://medium.com/p/a5a87ddf9c33).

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

Why the others are wrong:

- **A.** A token in the repository is a leaked secret, and it is tied to one person.
- **C.** Passwords should never be used for automation, and they belong to a person.
- **D.** Every deployment must authenticate.

![GitHub repository secrets: the host and the OAuth secret live in the CI secret store, not in the repo](images/p5-q5.jpeg)
*GitHub repository secrets: the host and the OAuth secret live in the CI secret store, not in the repo*

Review: [Ep 28](https://medium.com/p/0868d45c3917).

</details>
