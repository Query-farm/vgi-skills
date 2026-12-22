# VGI by Query Farm

VGI lets DuckDB and Haybarn call application code through a separate program called a worker. These four skills help you choose a connector or expose your own code through SQL.

| Skill | Example request |
| --- | --- |
| orchard | Which connector could assign photographers to stages while minimizing total walking time? |
| vgi-worker | Expose the shipping function in this TypeScript project to DuckDB. Keep the checkout logic unchanged. |
| vgi-test | Our worker returns the first batch of a large result and stops. Reproduce the missing rows and add a regression test. |
| vgi-package | Prepare this tested worker for a teammate on Linux and explain how to verify the extracted copy. |

## Try a pricing example

You can ask for a test design without a database or a worker.

> Our shipping price is $4 plus $1.50 for each started 500 grams. Which two parcels one gram apart will catch a rounding error? Show the expected SQL results and explain the bug.

A 500 g parcel costs $5.50 and a 501 g parcel costs $7.00. Rounding the number of half kilograms down would undercharge the second customer. In a real checkout project, the worker should call the original pricing function so the application and SQL share one rule.

## What this edition does

The Claude directory edition contains instructions and a dated Orchard index. Connector matching uses the bundled index. It cannot confirm live availability or a particular release's SQL signatures.

The skills can guide Claude through edits to requested project files, local tests and creation of a local archive. They use existing project tools and fictional test data. If a check needs a service or missing software, the skill provides a plan and identifies what remains unverified.

This edition includes no executable helpers or background services. Its instructions require no external lookups, uploads, downloads, account access or changes to machine settings. Claude Code's own permissions and data handling still apply.

[MIT license](LICENSE)
