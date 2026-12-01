# Managed vs External Tables in Unity Catalog: What DROP Really Deletes

*Episode 33 of a free Databricks Data Engineer Associate 2027 course. Who owns the files, why an external table needs an external location first, how UNDROP brings back a managed table within 7 days, and what happens to an external table's files when you drop it.*

▶ **Video:** [Managed vs External Tables in Unity Catalog (Ep 33)](https://youtu.be/F_usipbDFco), premieres 2 February 2027 at 9:00 AM ET. Full playlist: [Databricks Certified Data Engineer Associate 2027](https://www.youtube.com/playlist?list=PLNtcTC1lznQA).

```mermaid
flowchart LR
  M["Managed table<br/>Unity Catalog owns the storage"] --> MD["DROP: files deleted<br/>UNDROP within 7 days"]
  X["External table<br/>a path you own, via an<br/>external location"] --> XD["DROP: definition removed<br/>files stay"]
  style XD fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```
*The one difference the exam keeps asking about*

## The exam-style question

> In Unity Catalog, you drop an external table. What happens to its data files?
>
> A. They are deleted right away<br>B. They are deleted after 7 days<br>C. They stay; only the table definition is removed<br>D. They move to managed storage

Hold your answer. This opens Section 7: Governance and Security.

## 1. A managed table

```sql
DESCRIBE CATALOG EXTENDED freshcart;

CREATE OR REPLACE TABLE freshcart.gold.suppliers_managed AS
SELECT * FROM freshcart.bronze.suppliers;

DESCRIBE TABLE EXTENDED freshcart.gold.suppliers_managed;
```

A **managed** table stores its files in the managed storage location of its catalog or schema. You never give it a path: Unity Catalog decides where the files live, owns them, and manages their lifecycle. `DESCRIBE TABLE EXTENDED` shows Type: MANAGED. Managed tables also get predictive optimization (Episode 31).

![DESCRIBE TABLE EXTENDED showing Type MANAGED](../practice-questions/images/p6-q3.jpeg)
*`DESCRIBE TABLE EXTENDED` on a managed table: Type MANAGED, with predictive optimization*

## 2. An external table needs an external location

```sql
CREATE TABLE freshcart.gold.suppliers_external
LOCATION 's3://freshcart-landing/suppliers'
AS SELECT * FROM freshcart.bronze.suppliers;
```

In Free Edition this fails with `NO_PARENT_EXTERNAL_LOCATION`. An **external** table points at a path you own, and Unity Catalog only allows that path if it sits under an **external location**, which in turn uses a **storage credential**. `SHOW EXTERNAL LOCATIONS` and Catalog Explorer show 0 external locations and 0 credentials here, which is exactly why it fails.

![NO_PARENT_EXTERNAL_LOCATION error](../practice-questions/images/p7-q1.jpeg)
*No external location covers the path, so the external table cannot be created*

```mermaid
flowchart LR
  SC["Storage credential<br/>(cloud identity)"] --> EL["External location<br/>s3://bucket/path"]
  EL --> ET["External table<br/>LOCATION under that path"]
```
*What an external table needs before you can create it*

## 3. DROP and UNDROP

```sql
DROP TABLE freshcart.gold.suppliers_managed;
SHOW TABLES DROPPED IN freshcart.gold;
UNDROP TABLE freshcart.gold.suppliers_managed;
SELECT count(*) AS suppliers FROM freshcart.gold.suppliers_managed;  -- 20
```

Dropping a **managed** table deletes its data, but Unity Catalog keeps it recoverable for **7 days**: `SHOW TABLES DROPPED` lists it and `UNDROP TABLE` brings it back with all 20 rows. Dropping an **external** table only removes the table definition from the catalog; the files at the path are untouched. To move an existing external table into managed storage, use `ALTER TABLE ... SET MANAGED`.

![SHOW TABLES DROPPED listing suppliers_managed](images/ep33-tables-dropped.jpeg)
*The dropped managed table is still listed and can be restored with UNDROP*

| | Managed | External |
|---|---|---|
| Who chooses the path | Unity Catalog | You, under an external location |
| DROP TABLE | data deleted, UNDROP within 7 days | definition removed, files stay |
| Predictive optimization | yes | no |
| Needs | nothing extra | storage credential + external location |

## 4. The answer

**C: the files stay; only the table definition is removed.**

Nothing deletes an external table's files right away (A). The 7-day window (B) is the rule for managed tables. Files only move to managed storage (D) if you run `SET MANAGED`.

### Exam points

- Managed: Unity Catalog owns storage and lifecycle. External: you own the path.
- External tables need an external location, which needs a storage credential.
- DROP a managed table: data deleted, `UNDROP` within 7 days. DROP an external table: files stay.

## 5. Practice

**Q1.** Which command restores a managed table dropped yesterday?<br>
**Q2.** What does an external table need before you can create it?

<details><summary>Answers</summary>

Q1, `UNDROP TABLE`. Q2, an external location with a storage credential.

</details>

## Next

Next episode: [GRANT, REVOKE and DENY](ep34-grant-revoke-deny.md).

---

*Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions are used; every question is original.*
