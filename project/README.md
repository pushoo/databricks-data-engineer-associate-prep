# FreshCart: one project for the whole playlist

▶ **Watch the free course:** [Databricks Certified Data Engineer Associate 2027 playlist on YouTube](https://www.youtube.com/playlist?list=PLNtcTC1lznQA) · 📖 [Articles on Medium](https://medium.com/@sharma1997pushpak)

FreshCart is a fictional online grocery store. Every episode adds a layer to the same pipeline, so viewers never have to learn a new dataset.

```
generator -> volume (raw files)
   -> bronze (Auto Loader / COPY INTO)
   -> silver (cleaned, deduplicated, quality rules)
   -> gold (materialized views, streaming tables)
orchestrated by a Lakeflow Job with triggers
deployed as a bundle from GitHub
secured with grants, a row filter and a column mask
```

## The data

`generate_freshcart.py` uses only the Python standard library. Each call writes one new orders file; the same batch number always produces the same data.

| File | Format | Problems built in on purpose | Used to teach |
|---|---|---|---|
| `orders/orders_batch_NNN.json` | JSON lines, nested `delivery` struct and `items` array | About 3% duplicate rows; customer 1 places about 40% of orders; a `coupon_code` field appears from batch 3 | Incremental ingestion, schema evolution, `explode`, dedup, data skew |
| `customers/customers.csv` | CSV | Missing emails, mixed-case emails, stray spaces, lower-case cities, signup dates in three text formats | Cleaning nulls, standardizing types |
| `products/products.csv` | CSV | None; 20 rows | Broadcast joins |

## On your laptop

```bash
python project/generate_freshcart.py --out data/raw --batch 1
python project/generate_freshcart.py --out data/raw --batch 2
python project/generate_freshcart.py --out data/raw --batch 3   # new column arrives
```

## In Databricks Free Edition

1. Create a home for the project (SQL editor or a notebook):

```sql
CREATE CATALOG IF NOT EXISTS freshcart;
CREATE SCHEMA IF NOT EXISTS freshcart.raw;
CREATE VOLUME IF NOT EXISTS freshcart.raw.landing;
```

2. Paste the contents of `generate_freshcart.py` into a Python notebook cell and run it.
3. In the next cell:

```python
generate_batch("/Volumes/freshcart/raw/landing", batch_id=1)
```

4. Run it again with `batch_id=2`, `3`, ... whenever an episode needs new files to arrive.

If your workspace does not let you create a catalog, use the default `workspace` catalog and create the schema and volume inside it.

## Demo cues

| When you want to show... | Do this |
|---|---|
| Incremental ingestion picks up only new files | Generate the next batch, rerun the ingestion |
| COPY INTO and Auto Loader skip files already loaded | Rerun the ingestion without generating a batch |
| Schema evolution | Generate batch 3 |
| Duplicates | Count rows vs distinct `order_id` in bronze |
| Data skew | Group orders by `customer_id` and sort by count |
