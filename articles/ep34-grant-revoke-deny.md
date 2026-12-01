# Unity Catalog GRANT, REVOKE and DENY: The Minimum Privileges

*Episode 34 of a free Databricks Data Engineer Associate 2027 course. Grant a group exactly what it needs to read a schema, including tables created later, revoke it again, give a service principal what CI/CD needs, and see why DENY fails in Unity Catalog.*

▶ **Video:** [Unity Catalog GRANT, REVOKE and DENY (Ep 34)](https://youtu.be/CoVl8ePzUss), premieres 3 February 2027 at 9:00 AM ET. Full playlist: [Databricks Certified Data Engineer Associate 2027](https://www.youtube.com/playlist?list=PLNtcTC1lznQA).

```mermaid
flowchart LR
  C["USE CATALOG<br/>freshcart"] --> S["USE SCHEMA<br/>freshcart.gold"]
  S --> T["SELECT<br/>on the schema"]
  T --> F["every table in gold,<br/>including future ones"]
  style F fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```
*To read a table you need all three levels*

## The exam-style question

> An analyst must query every table in the `gold` schema, including tables created later. What is the minimum set of grants?
>
> A. SELECT on each table<br>B. USE CATALOG, USE SCHEMA, and SELECT on the schema<br>C. ALL PRIVILEGES on the catalog<br>D. Make the analyst the schema owner

Hold your answer.

## 1. Grant to a group, not to people

There are three kinds of **principal** in Unity Catalog: **users**, **groups** and **service principals**. Grant to groups: when someone joins or leaves, you change the group, not every grant. Create a group called `analysts` in the workspace settings, then check what it has:

```sql
SHOW GRANTS ON SCHEMA freshcart.gold;
```

## 2. GRANT and inheritance

```sql
GRANT USE CATALOG ON CATALOG freshcart TO `analysts`;
GRANT USE SCHEMA  ON SCHEMA  freshcart.gold TO `analysts`;
GRANT SELECT      ON SCHEMA  freshcart.gold TO `analysts`;
```

`USE CATALOG` and `USE SCHEMA` let the group reach the objects; on their own they read nothing. `SELECT` granted **on the schema** is inherited by every table in it, including tables created later. Privileges flow down: catalog to schema to table.

![SHOW GRANTS with SELECT and USE SCHEMA](images/ep34-grants-before-revoke.jpeg)
*Before REVOKE: `analysts` hold SELECT and USE SCHEMA on the gold schema*

## 3. REVOKE

```sql
REVOKE SELECT ON SCHEMA freshcart.gold FROM `analysts`;
```

Revoking at the schema removes the inherited access to every table at once.

![SHOW GRANTS after REVOKE: USE SCHEMA only](../practice-questions/images/p7-q2.jpeg)
*After REVOKE: only USE SCHEMA is left, so no table can be read*

## 4. Service principals

A service principal is an identity for automation, such as the CI/CD pipeline from Episode 28. Give it only what the deployment needs on the target schema, for example `USE SCHEMA`, `CREATE TABLE`, `MODIFY` and `SELECT`, and nothing on anything else.

## 5. Why DENY fails

```sql
DENY SELECT ON SCHEMA freshcart.gold TO `analysts`;  -- fails
```

Unity Catalog has **no DENY**. Access is closed by default, so you block access by not granting it, or by revoking it. Finer rules, such as hiding rows or columns, use row filters, column masks and ABAC policies (Episodes 35 and 36).

![DENY fails with UC_COMMAND_NOT_SUPPORTED](images/ep34-deny-not-supported.jpeg)
*DENY is rejected: Unity Catalog does not support it*

## 6. The answer

**B: USE CATALOG, USE SCHEMA, and SELECT on the schema.** The schema-level SELECT covers tables created later.

SELECT on each table (A) misses future tables. ALL PRIVILEGES on the catalog (C) gives far more than reading. Making the analyst the owner (D) hands over control, not just read access.

### Exam points

- Reading a table needs `USE CATALOG` + `USE SCHEMA` + `SELECT`.
- Grants on a catalog or schema are inherited by everything below, including future objects.
- Grant to groups; use service principals for automation.
- There is no DENY in Unity Catalog: don't grant, or revoke.

## 7. Practice

**Q1.** A user has SELECT on a table but cannot query it. What is missing?<br>
**Q2.** How do you block access in Unity Catalog?

<details><summary>Answers</summary>

Q1, `USE CATALOG` and `USE SCHEMA` on its parent objects. Q2, don't grant it, or revoke it (there is no DENY).

</details>

## Next

Next episode: [Row filters and column masks](ep35-row-filters-column-masks.md).

---

*Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions are used; every question is original.*
