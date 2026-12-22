# VGI by Query Farm

Bring existing code, files and APIs into SQL with Claude Code. VGI lets DuckDB and Haybarn call a separate program called a worker. Once a worker is attached, you can reuse it in SQL without an agent in the query path.

## Four skills

| Skill | Example request |
| --- | --- |
| orchard | Is there an existing connector that can assign three photographers to three stages with the least walking time? |
| vgi-worker | Expose our TypeScript shipping function in DuckDB. Keep the checkout code unchanged and test the half-kilogram boundary. |
| vgi-test | Our connector returns the first batch of a large result and stops. Reproduce the missing rows and add a regression test. |
| vgi-package | Prepare this tested worker for a teammate on Linux and explain how to verify the extracted copy. |

## Try it on a small problem

Ask Claude to compare the shipping costs of a 500 gram parcel and a 501 gram parcel. The [checkout tutorial](https://query.farm/tutorials/duckdb-business-rules/) includes a sample rate card. For US destinations, the expected difference is $1.50. Ask Claude to show which pricing function the query used and which engine ran it.

This directory edition contains instructions only. It uses your project's existing tools for local builds and SQL checks. It includes no runtime, worker programs or executable helpers. You can ask a documentation question without a local setup. Running a worker requires a compatible engine, the VGI extension and the worker's language tools. Catalog lookups use Query Farm's public documentation.

See the [VGI quickstart](https://query.farm/vgi/getting-started/) and [agent tutorials](https://query.farm/vgi/build-with-an-agent/). Report problems through [Query Farm support](https://github.com/Query-farm/vgi-skills/issues) with the engine version and a minimal example using fictional data.
