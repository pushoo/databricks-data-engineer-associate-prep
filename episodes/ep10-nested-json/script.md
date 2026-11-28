# Episode 10: JSON and nested data: narration

Recorded in five chunks. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

A column called items holds an array of structs. You need one row per item. Which function do you use?

Flatten? Explode? Collect list? Or from JSON?

Hold your answer. We will run it on real orders.

This is episode ten: nested data.

Every FreshCart order is one line of JSON. Inside it: a delivery object, and a list of items.

In Spark, an object becomes a struct. A list becomes an array.

Read one file with read files, and look at the schema.

Delivery is a struct with two fields: city and express. Items is an array of structs.

To reach inside a struct, use a dot. Delivery dot city.

Arrays have a size, and you can index them. Items, zero, is the first item.

And you can chain them. Items zero, dot product ID.

Now the big one. Explode.

Explode takes an array and returns one row for each element.

Order two had four items. After explode, order two has four rows.

Two hundred and six order rows become six hundred and eighteen item rows.

Then pull the fields out with a dot: product ID, quantity, unit price.

But our bronze table is different. Auto Loader stored delivery and items as strings.

A dot does not work on a string. You get an error: need a complex type, but got string.

For JSON strings, use a colon. Delivery colon city.

The colon extracts a field from a JSON string. And the result is always a string.

So cast it. Two colons, then the type. Express, cast to boolean.

To turn the whole string into a real array, use from JSON, with a schema.

Do not want to type the schema? Schema of JSON builds it from a sample.

Now put it together. One statement, from bronze to silver.

From JSON turns items into an array. Explode makes one row per item. The colon pulls the city out of delivery.

Cast the IDs and the timestamp, and multiply quantity by price for a line total.

The result is a flat table called order items, in the silver schema. One thousand eight hundred and eighty rows, from all three files.

Flat tables are easy to join. Here are the top products by revenue. Coffee beans win.

One warning. Explode drops the row when the array is empty or null. Explode outer keeps it.

And the duplicate orders from the raw files are still in there. We remove them in a later episode.

Back to the question. One row per item in an array.

Explode. Answer B.

Flatten merges nested arrays into one. Collect list goes the other way. From JSON parses a string.

Two quick questions. Pause after each one.

One. Which syntax reads a field from a JSON string column?

A colon. Column, colon, field.

Two. What type does the colon return?

A string. Cast it if you need something else.

That is nested data: dot for structs, colon for JSON strings, explode for arrays. The notebook is in the repo, linked below.

Next episode: Lakeflow Connect, and ingestion without code. Subscribe so you do not miss it.
