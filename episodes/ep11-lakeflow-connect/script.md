# Episode 11: Lakeflow Connect: standard vs managed connectors: narration

Recorded in short chunks in the cloned voice. Paragraph breaks are the on-screen beats.

Here is an exam-style question.

Your team needs incremental ingestion from Salesforce, and nobody wants to write or maintain code for it. What do you use?

Auto Loader? A Lakeflow Connect managed connector? COPY INTO? Or a JDBC read in a notebook?

Hold your answer. We are going to open the connectors and look.

This is episode eleven: Lakeflow Connect.

Lakeflow Connect is the name for the ways data gets into Databricks. They come in two kinds.

Standard connectors are the ones you have already used in this series. File upload, Auto Loader, read files and COPY INTO.

You write the code, or you click through an upload. You own the logic.

Managed connectors are different. You configure them, you do not code them.

Open Add data. Under Databricks connectors you see Salesforce, Workday, SQL Server, Google Analytics, ServiceNow and more.

Pick SQL Server. The wizard has the same steps for every managed connector. A connection, the ingestion setup, the source tables, the destination, and a schedule.

The connection holds the host, the port and how to sign in. It is a Unity Catalog object, so access to it is governed like a table.

For a database, there is one more piece: a gateway. It runs close to the database and reads the change log, so only changed rows travel.

Then an ingestion pipeline lands those changes in streaming tables. Incremental, with change data capture, and no code from you.

There is no SQL Server for us to reach, so we cancel here. Now the standard path, with a local file.

FreshCart has a new partner list: suppliers dot CSV. Choose Create or modify table, and drop the file in.

The preview reads twenty rows and four columns. Pick the catalog, freshcart. The schema, bronze. The table name, suppliers. Create.

Catalog Explorer opens on the new table. Columns, types, and sample data.

In a notebook, describe detail shows a Delta table, managed by Unity Catalog.

Select from it: twenty rows, supplier and product.

And show connections returns nothing. An upload needs no connection. Only managed connectors do.

So the rule for the exam. A SaaS app or a database, incremental, little code: a managed connector.

Files in cloud storage, or your own logic: a standard connector.

Back to the question. Salesforce, incremental, no code to maintain.

A Lakeflow Connect managed connector. Answer B.

Auto Loader and COPY INTO read files, not Salesforce. A JDBC notebook is code you maintain.

Two quick questions. Pause after each one.

One. Which managed connector piece reads the database change log, close to the source?

The ingestion gateway.

Two. You upload a CSV with Create or modify table. Do you need a Unity Catalog connection?

No. Connections are for managed connectors.

That is Lakeflow Connect: standard connectors you code, managed connectors you configure. The notebook is in the repo, linked below.

Next episode: REST APIs, JDBC and unstructured files, and how to pick the right ingestion tool. Subscribe so you do not miss it.
