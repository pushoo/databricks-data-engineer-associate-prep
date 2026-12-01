# Unity Catalog ABAC Policies: Mask Every PII Column in a Schema with One Policy

*Episode 36 of a free Databricks Data Engineer Associate 2027 course. Tag personal-data columns with a governed tag, write one masking function and one schema-level policy, and watch a table created later get masked with no extra work.*

▶ **Video:** [Unity Catalog ABAC Policies (Ep 36)](https://youtu.be/kHjNu9m52cA), premieres 5 February 2027 at 9:00 AM ET. Full playlist: [Databricks Certified Data Engineer Associate 2027](https://www.youtube.com/playlist?list=PLNtcTC1lznQA).

```mermaid
flowchart LR
  T["Governed tag<br/>pii on columns"] --> P["One ABAC policy<br/>ON SCHEMA freshcart.gold"]
  F["Masking function<br/>mask_pii"] --> P
  P --> A["customer_contacts<br/>email, phone"]
  P --> B["couriers<br/>phone"]
  P --> C["supplier_contacts<br/>created later: masked too"]
  style P fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```
*Tags say what the data is; one policy says who sees it*

## The exam-style question

> Every personal-data column in every table of a schema must be masked, including tables created next month. What scales best?
>
> A. A column mask on each column<br>B. A view for each table<br>C. A governed tag on the columns and one ABAC policy on the schema<br>D. A row filter on each table

Hold your answer.

## 1. Tag the columns

First remove the Episode 35 mask and filter, then tag every column that holds personal data:

```sql
ALTER TABLE freshcart.gold.customer_contacts ALTER COLUMN email DROP MASK;
ALTER TABLE freshcart.gold.customer_contacts DROP ROW FILTER;

ALTER TABLE freshcart.gold.customer_contacts ALTER COLUMN email SET TAGS ('pii' = 'email');
ALTER TABLE freshcart.gold.customer_contacts ALTER COLUMN phone SET TAGS ('pii' = 'phone');
ALTER TABLE freshcart.gold.couriers          ALTER COLUMN phone SET TAGS ('pii' = 'phone');
```

## 2. One masking function

```sql
CREATE OR REPLACE FUNCTION freshcart.gold.mask_pii(val STRING)
RETURN '[REDACTED]';
```

Unlike Episode 35, the function does not check groups: the policy decides who it applies to.

## 3. One policy on the schema

```sql
CREATE OR REPLACE POLICY mask_pii_gold
ON SCHEMA freshcart.gold
COMMENT 'Mask every column tagged pii'
COLUMN MASK freshcart.gold.mask_pii
TO `account users` EXCEPT `pii_readers`
FOR TABLES
MATCH COLUMNS has_tag('pii') AS pii_col
ON COLUMN pii_col;
```

The first attempt fails: `pii` was an ordinary tag, and **ABAC policies match only governed tags**. A governed tag is defined at the account level, with controlled values and controlled permissions to assign it. Create `pii` as a governed tag, re-tag the columns, and the same statement succeeds.

Read the policy as a sentence: on every table in `freshcart.gold`, for every column tagged `pii`, apply `mask_pii` to all account users except the `pii_readers` group.

![SHOW POLICIES listing mask_pii_gold](../practice-questions/images/p7-q5.jpeg)
*`SHOW POLICIES` lists the schema-level policy*

## 4. Existing tables, and a new one

```sql
SELECT * FROM freshcart.gold.customer_contacts;  -- 8 rows, email and phone show [REDACTED]
SELECT * FROM freshcart.gold.couriers;           -- 3 rows, phone shows [REDACTED]

CREATE OR REPLACE TABLE freshcart.gold.supplier_contacts AS
SELECT * FROM VALUES
  (1, 'Green Valley Farms', '555-0101'),
  (2, 'Northside Dairy',    '555-0102'),
  (3, 'Harbour Bakery',     '555-0103')
AS (supplier_id, supplier_name, phone);

ALTER TABLE freshcart.gold.supplier_contacts ALTER COLUMN phone SET TAGS ('pii' = 'phone');
SELECT * FROM freshcart.gold.supplier_contacts;  -- phone shows [REDACTED]

SHOW POLICIES ON SCHEMA freshcart.gold;
```

The new table needed no new mask and no new grant: tagging the column was enough, because the schema policy already matches it.

![customer_contacts with email and phone REDACTED](../practice-questions/images/p7-q4.jpeg)
*Existing table: every pii-tagged column shows [REDACTED]*

![New supplier_contacts table with phone REDACTED](images/ep36-new-table-masked.jpeg)
*A table created after the policy: tagging `phone` was enough to mask it*

## 5. The answer

**C: a governed tag on the columns and one ABAC policy on the schema.** New tables are covered as soon as their columns are tagged.

A mask on each column (A) and a view for each table (B) are manual work for every new table. A row filter (D) hides whole rows, not columns.

### Exam points

- ABAC = attribute-based access control: policies match governed tags, not table names.
- `CREATE POLICY ... ON SCHEMA` (or catalog) applies to current and future tables.
- `TO ... EXCEPT ...` chooses who the mask applies to.
- Episode 35's per-table masks and filters are fine for one table; ABAC scales across many.

## 6. Practice

**Q1.** Why did the first `CREATE POLICY` fail?<br>
**Q2.** A new table in the schema gets a column tagged `pii`. What do you need to add?

<details><summary>Answers</summary>

Q1, `pii` was not a governed tag. Q2, nothing: the schema policy already covers it.

</details>

## Next

Next: practice questions on governance.

---

*Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions are used; every question is original.*
