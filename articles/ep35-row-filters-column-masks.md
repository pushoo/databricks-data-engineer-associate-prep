# Unity Catalog Row Filters and Column Masks: One Table, Different Answers per Group

*Episode 35 of a free Databricks Data Engineer Associate 2027 course. Hide email addresses with a column mask, limit rows by region with a row filter, and drive both from group membership. No views and no copies.*

▶ **Video:** [Unity Catalog Row Filters and Column Masks (Ep 35)](https://youtu.be/3Us1xwgDGjQ), premieres 4 February 2027 at 9:00 AM ET. Full playlist: [Databricks Certified Data Engineer Associate 2027](https://www.youtube.com/playlist?list=PLNtcTC1lznQA).

```mermaid
flowchart LR
  Q["SELECT * FROM<br/>customer_contacts"] --> F["Row filter on region<br/>regional_managers: all rows<br/>everyone else: East only"]
  F --> M["Column mask on email<br/>support_leads: real email<br/>everyone else: ***"]
  M --> R["What this user sees"]
  style M fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
  style F fill:#FFF3B0,stroke:#F2B800,stroke-width:3px
```
*Both rules run inside the table, for every query*

## The exam-style question

> A customer table must hide email addresses from everyone outside the `support_leads` group, and people outside `regional_managers` should only see rows for the East region. What should you use?
>
> A. A separate view for each group<br>B. A column mask on email and a row filter on region<br>C. Two copies of the table<br>D. Column-level grants

Hold your answer.

## 1. The table

`freshcart.gold.customer_contacts` has 8 rows across three regions (East, West and North), with an `email` column that most people should not see.

## 2. A column mask on email

A mask is a SQL function that receives the column value and returns what the current user may see:

```sql
CREATE OR REPLACE FUNCTION freshcart.gold.mask_email(email STRING)
RETURNS STRING
RETURN CASE
  WHEN is_account_group_member('support_leads') THEN email
  ELSE '***'
END;

ALTER TABLE freshcart.gold.customer_contacts
  ALTER COLUMN email SET MASK freshcart.gold.mask_email;
```

Query the table again: everyone outside `support_leads` now sees `***` in the email column. The mask applies to **everyone**, the table owner included.

## 3. A row filter on region

A row filter is a SQL function that returns TRUE for the rows the current user may see:

```sql
CREATE OR REPLACE FUNCTION freshcart.gold.region_filter(region STRING)
RETURNS BOOLEAN
RETURN is_account_group_member('regional_managers') OR region = 'East';

ALTER TABLE freshcart.gold.customer_contacts
  SET ROW FILTER freshcart.gold.region_filter ON (region);
```

The same `SELECT` now returns 4 rows, the East region only, for anyone outside `regional_managers`.

![Masked emails and East-only rows](images/ep35-mask-and-filter.jpeg)
*Both rules at once: emails masked, only the 4 East rows returned*

## 4. Check it, then change the group

`DESCRIBE TABLE EXTENDED` shows the mask on `email` and the row filter on the table. Add yourself to `support_leads`, wait about a minute for the group change to reach the workspace, and query again: the real emails come back, with no change to the table.

![Real emails for a support_leads member](images/ep35-support-leads-unmasked.jpeg)
*After joining `support_leads`: real emails, but still East only, because the row filter is a separate rule*

`is_account_group_member()` checks **account-level** groups, which is what Unity Catalog uses.

## 5. The answer

**B: a column mask on email and a row filter on region.** Both live on the table itself, so every query, tool and user gets the right answer.

Separate views (A) are many objects to keep in sync, and users can still query the base table. Two copies (C) drift apart. Column-level grants (D) do not exist in Unity Catalog.

### Exam points

- Column mask: `ALTER TABLE ... ALTER COLUMN col SET MASK func`. Row filter: `ALTER TABLE ... SET ROW FILTER func ON (col)`.
- Both are SQL functions; use `is_account_group_member()` inside them.
- They apply to everyone, owners included, and to every query on the table.
- For the same rules across many tables, use ABAC policies (Episode 36).

## 6. Practice

**Q1.** Does a column mask apply to the table owner?<br>
**Q2.** Which function checks group membership inside a mask or filter?

<details><summary>Answers</summary>

Q1, yes: it applies to everyone, owners included. Q2, `is_account_group_member()`.

</details>

## Next

Next episode: [ABAC policies](ep36-abac-policies.md).

---

*Independent study project. Not affiliated with or endorsed by Databricks. No real exam questions are used; every question is original.*
