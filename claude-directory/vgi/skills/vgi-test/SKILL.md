---
name: vgi-test
description: Test or repair an existing VGI worker in DuckDB or Haybarn. Use for failed attachments, missing functions, SQL binding errors, Arrow schema mismatches or incomplete query results.
---

# Diagnose a VGI worker through SQL

Preserve the current language, engine and test conventions. Start with a minimal failing query, the expected result and the observed error or rows. For a project with an existing SQL suite, reproduce the failure there before changing the implementation. Use fictional data for a service fixture.

## Find the first failing layer

- **Attachment fails.** Compare the worker's platform, runtime and advertised protocol with the engine and extension versions. Check whether the worker started. Standard stream workers reserve standard output for Arrow data.
- **The function is missing or will not bind.** Compare the attached catalog alias, schema, registered function name, parameter order and exact SQL types. Check how the engine types a null argument.
- **Values are wrong.** Compare a direct library result with one SQL row. Check units, integer width, nullability, column order and type conversion.
- **Rows disappear.** Try an empty result, one complete batch and one additional row. Check the first and last identifiers as well as the count. Inspect pagination and end-of-stream handling if the last row disappears.

## Verify the repair

Add a regression assertion that fails for the original reason. Rebuild the affected worker and use a fresh connection to avoid reusing an older process. Rerun the failing case and the relevant project checks. Keep expected results tied to the user's contract.

Report the failing layer, change, query and observed results. Name the engine that ran each check. A test through Haybarn does not establish that a separate DuckDB run succeeded. If a prerequisite is missing, report the gap and link to the [VGI setup guide](https://query.farm/vgi/getting-started/).
