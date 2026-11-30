# Section 7: Governance and Security (15%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

Script material for video **P7**. Revises Ep 33-36. Original questions; verify against the docs before recording.

## Question 1

What happens when `DROP TABLE` is run on an external table in Unity Catalog?

- **A.** The table's metadata is removed and the data files stay in cloud storage
- **B.** The metadata and the data files are both deleted
- **C.** The table becomes a managed table
- **D.** The command fails, because external tables cannot be dropped

<details>
<summary>Answer</summary>

**A.** Unity Catalog does not manage the lifecycle of an external table's files. Dropping a managed table removes the data as well.

</details>

## Question 2

A user was granted `SELECT` on `main.sales.orders` but still gets a permission error when querying it. What is the most likely cause?

- **A.** The user also needs `MODIFY` on the table
- **B.** The table must be converted to an external table
- **C.** The user lacks `USE CATALOG` on `main` or `USE SCHEMA` on `main.sales`
- **D.** `SELECT` only works on views

<details>
<summary>Answer</summary>

**C.** Reading a table needs the table privilege plus the usage privileges on its parent catalog and schema.

</details>

## Question 3

What is the effect of `GRANT SELECT ON SCHEMA main.sales TO analysts`?

- **A.** It applies only to tables that exist today
- **B.** The `analysts` group gets `SELECT` on all current and future tables and views in the schema
- **C.** It grants `SELECT` on every schema in the catalog
- **D.** It has no effect until repeated on each table

<details>
<summary>Answer</summary>

**B.** Privileges granted on a schema or catalog are inherited by the objects inside it, including ones created later.

</details>

## Question 4

On one table, only members of the `hr` group should see real email addresses. Everyone else should see a masked value. Which feature fits?

- **A.** A row filter
- **B.** Revoking `SELECT` on the table
- **C.** A second copy of the table without the column
- **D.** A column mask

<details>
<summary>Answer</summary>

**D.** A column mask applies a function to a column and returns the real or masked value depending on who is asking. A row filter hides rows, not column values.

</details>

## Question 5

A company wants every column tagged as PII, across hundreds of tables, masked for non-privileged users. The rule should be defined once. What should they use?

- **A.** A separate column mask applied to each table by hand
- **B.** A dynamic view for each table
- **C.** An ABAC policy based on governed tags
- **D.** `REVOKE SELECT` on every table

<details>
<summary>Answer</summary>

**C.** ABAC policies attach filtering and masking rules to tags, so one policy covers every tagged column in scope.

</details>
