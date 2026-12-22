---
name: orchard
description: Find an existing SQL connector in Orchard for DuckDB or Haybarn. Use for questions about supported services, file formats, datasets or solvers, and for queries using a released connector.
---

# Find a connector and verify its SQL

## Match the requested operation

Start with the [Orchard catalog guide](https://query.farm/products/orchard/agents/index.md). Search the public catalog using a short service or operation name. Keep private project details and data out of searches. If a search is empty, try a supported operation or column name before concluding that a connector is unavailable.

Check the exact object declaration linked from the chosen connector. A name match does not establish that an operation is supported. Confirm whether the object is a table or function, its schema, required arguments, overload types and output columns. For a question about availability or hosting, answer from the documentation and stop there.

## Match the environment

Respect the requested engine and deployment model. Compare the published release, platform and protocol requirements with the user's setup. If access or software is missing, explain the prerequisite and refer the user to the connector's setup instructions. Leave account setup to the user. Do not ask for or inspect secret values.

## Check a result

When the user wants execution and the connector is already configured, start with a small read-only query. Bound remote work with the connector's own date, page or record limits. A limit on SQL output may still allow a full remote scan.

Check types, units, nulls and row counts. For an assignment problem, verify that each person and stage appears exactly once and sum the actual costs. Report the connector release, object reference, SQL and observed result. Label an example from the catalog as an example if you could not run it.
