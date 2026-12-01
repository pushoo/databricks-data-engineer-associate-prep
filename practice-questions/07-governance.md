# Section 7: Governance and Security (15%)

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Written guides](../articles/README.md)

Script material for video **P7**. Revises Ep 33-36. Original questions. Every answer explains why each wrong option is wrong, with a diagram or a real Databricks screenshot where it helps.

## Question 1

What happens when `DROP TABLE` is run on an external table in Unity Catalog?

- **A.** The table's metadata is removed and the data files stay in cloud storage
- **B.** The metadata and the data files are both deleted
- **C.** The table becomes a managed table
- **D.** The command fails, because external tables cannot be dropped

<details>
<summary>Answer</summary>

**A.** Unity Catalog does not manage the lifecycle of an external table's files. Dropping a managed table removes the data as well.

Why the others are wrong:

- **B.** That is what happens to a managed table.
- **C.** Dropping never converts a table.
- **D.** External tables can be dropped.

```mermaid
flowchart LR
  M["DROP managed table"] --> MD["Data deleted<br/>UNDROP within 7 days"]
  X["DROP external table"] --> XD["Definition removed<br/>files stay"]
  style XD fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![An external table needs an external location first; in Free Edition there is none, so CREATE fails](images/p7-q1.jpeg)
*An external table needs an external location first; in Free Edition there is none, so CREATE fails*

Review: [Ep 33](../articles/ep33-managed-vs-external.md).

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

Why the others are wrong:

- **A.** `MODIFY` is for writing, not reading.
- **B.** Managed or external makes no difference to permissions.
- **D.** `SELECT` works on tables and views.

```mermaid
flowchart LR
  C["USE CATALOG main"] --> S["USE SCHEMA main.sales"] --> T["SELECT on orders"]
  style C fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
  style S fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![SHOW GRANTS: analysts have USE SCHEMA but no SELECT, so they still cannot read a table](images/p7-q2.jpeg)
*SHOW GRANTS: analysts have USE SCHEMA but no SELECT, so they still cannot read a table*

Review: [Ep 34](../articles/ep34-grant-revoke-deny.md).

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

Why the others are wrong:

- **A.** Schema grants are inherited by tables created later too.
- **C.** A schema grant stays in that schema.
- **D.** It takes effect immediately for every table in the schema.

```mermaid
flowchart LR
  G["GRANT SELECT ON SCHEMA"] --> T1["orders (today)"]
  G --> T2["returns (today)"]
  G --> T3["refunds (next month)"]
  style G fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![SHOW GRANTS ON SCHEMA lists what each principal has at schema level](images/p7-q2.jpeg)
*SHOW GRANTS ON SCHEMA lists what each principal has at schema level*

Review: [Ep 34](../articles/ep34-grant-revoke-deny.md).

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

Why the others are wrong:

- **A.** A row filter hides rows, not values in a column.
- **B.** Revoking `SELECT` hides the whole table, not just the column.
- **C.** A second copy drifts out of date.

![Masked columns: email and phone show [REDACTED] while the rest of the row is unchanged](images/p7-q4.jpeg)
*Masked columns: email and phone show [REDACTED] while the rest of the row is unchanged*

Review: [Ep 35](../articles/ep35-row-filters-column-masks.md).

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

Why the others are wrong:

- **A.** Hundreds of masks to apply and keep in sync, and new tables are missed.
- **B.** Hundreds of views, and users can still query the base tables.
- **D.** Revoking hides whole tables, not just PII columns.

```mermaid
flowchart LR
  T["Governed tag pii<br/>on columns"] --> P["One ABAC policy<br/>on the schema or catalog"]
  P --> A["every tagged column,<br/>today and later"]
  style P fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```

![SHOW POLICIES: one column-mask policy on the whole schema](images/p7-q5.jpeg)
*SHOW POLICIES: one column-mask policy on the whole schema*

Review: [Ep 36](../articles/ep36-abac-policies.md).

</details>
