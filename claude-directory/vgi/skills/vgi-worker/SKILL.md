---
name: vgi-worker
description: Build or extend a custom SQL connector, table function or scalar function in DuckDB or Haybarn. Use VGI to model an API with fixtures, read a custom file format or call application code from SQL in Python, TypeScript, Go, Rust, Java or C#.
---

# Build a SQL interface for existing code

## Define the contract

Work within the user's project. Use only existing local dependencies, declarations and examples. Model external services with fictional fixtures. If a build or check needs network access, additional software or machine configuration, give the user a plan for that step and mark it unverified.

Identify the inputs, SQL types, function name and expected output. Keep the project's language, dependency versions and tests. Check registration signatures against the project's SDK. If the project has no SDK example or local declarations, draft the SQL contract and test cases and explain what is needed to finish the implementation.

Choose the smallest interface that fits the data.

- For one result per input row, use a scalar function. Preserve the input length, row order and null behavior.
- For rows from a file or API, use a table function. Specify the output columns, when to stop reading and how to report a source error.
- For grouped results, use an aggregate. Decide what an empty group means and how to combine partial results.
- For a collection of discoverable tables, use a catalog with explicit schema names.

## Implement the worker

Use the existing application function as the source of truth. For example, a shipping worker should call checkout's pricing function for each destination and weight. Copying its rate card into SQL introduces a second pricing rule.

Match the registered function and Arrow types to the SQL contract. Keep standard output reserved for the protocol on a standard stream transport. Send diagnostics to standard error. Preserve batch boundaries and avoid retaining references to reused buffers.

## Demonstrate the result

With the project's existing tools, exercise the worker through the requested engine. Verify an ordinary value, a boundary and a missing input. For shipping, compare parcels one gram apart at a rate threshold and check that a destination without a rate stays unknown. For a table, also check empty input and a result spanning multiple batches. Use local fixtures for external services.

Report the changed files, runtime versions, attachment and query statements with fictional values, expected and observed rows, and any untested conditions. If the engine is unavailable, distinguish the implementation and unit checks from the outstanding SQL check.
