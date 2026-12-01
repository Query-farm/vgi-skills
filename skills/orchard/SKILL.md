---
name: orchard
description: Find, set up, and query released SQL connectors for APIs, files, datasets, and libraries through DuckDB or Haybarn using the Orchard catalog. Use for choosing an existing connector, checking its capabilities or hosting, and running its documented SQL. Custom connector implementation belongs to a worker-building workflow.
---

# Use Orchard connectors

Help the user get the requested data or calculation through a released connector. Preserve their selected engine, deployment preference, and task scope. For a documentation question, answer it without installing workers or generating unsolicited SQL.

## Find the connector and its current contract

Orchard's maintained entry point is https://query.farm/products/orchard/llms.txt. Connector versions, installation recipes, hosting availability, credentials, and object signatures come from its live references; do not copy a catalog or release pins into this skill.

- If the slug is known, read `https://query.farm/products/orchard/connectors/{slug}/index.md` directly. If it is unavailable, use search.
- Otherwise search `https://query.farm/products/orchard/api/v1/search.json` with a short service or task phrase in `q`. The default returns five connectors; `limit` accepts 1–20. Use a URL-encoding HTTP client rather than constructing a query string from raw user input.
- Follow the chosen result's setup Markdown or JSON link. Read one format; they contain the same setup facts. Inspect other candidates only when the choice is unresolved. An empty search is not proof that a capability is unsupported.
- For SQL, follow the example's or search result's exact object links first. If necessary, search with `kind=object`, `connector={slug}`, and a short object/capability phrase. Follow `next` for more results. Read one Markdown or JSON declaration per needed object.

The full search contract and cursor recovery are at https://query.farm/products/orchard/agents/index.md; consult it when needed. For hosting, authentication, and capability questions, stop once the requested facts are established.

## Choose setup that fits the task

Read the connector's runtime contract and use its declared engine and VGI protocol versions. Verify the actual engine before installation or execution; explain an incompatible environment and use a compatible isolated runtime when the task permits. Keep the user's existing project dependencies unchanged unless updating them is part of the task.

Use the release-pinned recipe from the connector reference. Respect a specified deployment choice. For a request to run locally, use a supported local recipe without requiring an Orchard account. Self-hosted connections need the user's real endpoint; Query Farm hosting is available only when the connector metadata says so. Obtain the deployment-specific connection from the console after a requested hosted deployment. Creating an account or paid deployment must be within the user's authorization.

Service credentials, deployment authentication, and input files are separate prerequisites. Read the service-level authentication mode and any per-operation exceptions. Required secret fields do not necessarily mean every operation needs a token. Use supplied environment variables or the project's secret store; keep secret values out of saved SQL, logs, and answers. Ask for missing prerequisites only when they affect the requested work.

Install and load VGI with the published setup for the selected engine. Use `LOAD vgi FROM query_farm` when the extension is installed in that repository. Attach the connector before creating its declared secret types. Replace placeholders and omit unused optional secret parameters. Native DuckDB and Haybarn 2.0.1 do not provide SQL `getenv()`. Read environment variables in the application and pass values through client parameter bindings when creating secrets; do not copy unsupported environment helpers from worker snippets.

## Write and verify the query

Preserve the catalog alias and schema, table versus function syntax, overload types, table inputs, named arguments, and return columns from the exact declaration. Missing metadata is unknown. Check documented capabilities before proposing an operation; a write-capable token does not add writes to a read-only connector.

Use documented filtering and pagination arguments to bound remote work where available. SQL `LIMIT` alone does not guarantee that the connector makes only a bounded number of upstream requests. Start with a small query that establishes the requested behavior before a larger extraction.

When execution is requested and prerequisites are available:

1. Confirm the engine with `SELECT version()`. After loading VGI, inspect `vgi_protocols(<the actual LOCATION string>)` and confirm the `vgi.v3` protocol matches the connector's published runtime contract. Stop and report a mismatch instead of claiming compatibility.
2. Follow the pinned setup and run the user's query. Do not execute a query merely to answer a documentation question.
3. Check the result against the task: column types, units, currency grouping, nulls, row counts, or artifact format as relevant. A successful ATTACH alone does not verify the query.

If execution fails, distinguish missing prerequisites from a SQL or connector failure. Repair issues within the task's scope and rerun the affected check; report a persistent failure with the actual error. Do not invent a replacement function or treat an unavailable service as success.

Return the selected connector and release, relevant sources, reproducible setup/query with secret values omitted, and what actually happened. A saved `captured_result` is evidence for that exact saved example. Catalog verification, expected output, and a new execution are different evidence; label them accurately.
