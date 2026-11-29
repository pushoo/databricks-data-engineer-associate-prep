# Episode 14: Columns, rows and arrays: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

In PySpark, you need the domain part of an email column. Which expression works?

F dot split of email on the at sign, get item one? F dot explode of email? F dot substring of email and the at sign? Or column email dot drop?

Hold your answer. We are going to reshape the silver customers.

This is episode fourteen: columns, rows and arrays.

Start with the silver customers table from last episode. Customer ID, full name, email, city and signup date.

Now chain four column operations.

With column email domain: split the email on the at sign, and get item one. Item zero is the name, item one is the domain.

With column name parts: split the full name on a space. That gives an array.

With column first name: take element zero of that array.

With column renamed: signup date becomes joined on.

And drop the helper column, name parts.

Display it. The new columns sit next to the old ones.

Rows next. Filter keeps rows where a condition is true.

City equals Toronto, and email is not null. In PySpark, each condition goes in brackets, joined with an ampersand.

Five hundred customers. Seventy two of them in Toronto with an email.

The same thing in SQL, side by side.

Split of full name, element zero, for the first name. Split part of the email, part two, for the domain. And a where clause with the same filter.

PySpark and SQL, same answer. The exam shows both, so read both.

Now arrays. Collect set groups values into an array, without duplicates. Collect list would keep duplicates.

For every customer, collect the set of product IDs they bought.

Size counts the items. Order by size: customer one has bought all twenty products.

And explode goes back the other way. One row per array element.

Customer two has three products in the array. Explode it, and you get three rows.

Back to the question. The domain of an email.

F dot split on the at sign, get item one. Answer A.

Explode works on arrays and maps, not strings. Substring takes positions, not a character.

Two quick questions. Pause after each one.

One. Which function builds an array of values per group, without duplicates?

Collect set.

Two. Which method renames a column in PySpark?

With column renamed.

That is columns, rows and arrays: with column, drop, rename, filter, split and explode. The notebook is in the repo, linked below.

Next episode: joins and unions, and the union trap that silently mixes up your columns. Subscribe so you do not miss it.
