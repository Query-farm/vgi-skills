# VGI skills for coding agents

**Query an API, a file, or your own code from SQL.** Ask your agent to find an existing [Orchard connector](https://query.farm/products/orchard/) or build a custom one in Python, TypeScript, Go, Rust, Java, or C#. It can test the result in DuckDB or Haybarn and leave you the SQL to run again.

```sh
npx skills add Query-farm/vgi-skills --skill '*'
```

Run this in your project, choose your agent, then start a fresh session. [Install one skill or use a native plugin](#installation-options).

<a href="https://query.farm/media/agent-tutorials/duckdb-api-claude-code.mp4"><img src="assets/github-releases.jpg" width="500" alt="Watch the 34-second demo of Claude Code turning GitHub releases into a DuckDB table"></a>

**[Watch the 34-second demo](https://query.farm/media/agent-tutorials/duckdb-api-claude-code.mp4)** · [Copy the prompt and run the SQL](https://query.farm/tutorials/duckdb-api-claude-code/)

The newest release is a pre-release. The biggest version number belongs to an older build. Can your agent join a local inventory to GitHub releases and pick the right tag? The tutorial includes a repeatable test for both mistakes.

## Choose a skill

| What you want to do | Skill | What you get |
| --- | --- | --- |
| Find a ready-made connector | [`orchard`](skills/orchard/) | A matching connector, its setup requirements and a verified query |
| Build a custom connector or SQL function | [`vgi-worker`](skills/vgi-worker/) | A local worker, tests and the exact `ATTACH` and `SELECT` statements |
| Fix a failing worker | [`vgi-test`](skills/vgi-test/) | A reproduction, a diagnosis and a regression test |
| Share a working connector | [`vgi-package`](skills/vgi-package/) | A tested archive, checksums and runtime instructions |

A [VGI worker](https://query.farm/vgi/) is a program your SQL engine calls. Once it works, you can rerun the query without the coding agent. New builds use the matching [starter kit](skills/vgi-worker/references/starters.md). Existing projects keep their language and tooling.

## Three prompts to try

**Use a connector that already exists**

```text
Use the orchard skill to find a local assignment solver for DuckDB.
Two photographers can cover either stage. Ada needs 3 minutes to reach
Hall and 4 to reach Pier. Bea needs 4 to Hall and 10 to Pier. Assign one
photographer to each stage. Show the SQL and verify the 8-minute minimum.
```

**Call a Python library from SQL**

```text
Use vgi-worker to wrap Python's phonenumbers library as a DuckDB function.
Normalize 020 7946 0123 with region GB and +44 20 7946 0123 to the same
value. Return NULL for invalid numbers or extensions. Test all three cases
in DuckDB and leave me the SQL to run again.
```

**Reuse a rule from your application** · [Get the sample checkout code](https://query.farm/tutorials/duckdb-business-rules/)

```text
Use vgi-worker to expose quoteCents from src/rates.ts as a DuckDB
function. Import the existing TypeScript code unchanged. Show me which
orders lose money after shipping and which have no quote. Test the
weight boundary with two packages one gram apart.
```

## Six runnable tutorials

| Example | Try it with |
| --- | --- |
| [Make your existing Python library callable from SQL](https://query.farm/tutorials/duckdb-python-library/) | Python and international phone numbers |
| [Query your own application’s business logic from DuckDB](https://query.farm/tutorials/duckdb-business-rules/) | TypeScript checkout rules |
| [Turn any REST API into a DuckDB table with Claude Code](https://query.farm/tutorials/duckdb-api-claude-code/) | GitHub releases and a local CSV |
| [Give Codex access to hundreds of SQL connectors](https://query.farm/tutorials/duckdb-connectors-codex/) | Orchard and OR-Tools |
| [Build a DuckDB extension without writing C++](https://query.farm/tutorials/duckdb-without-cpp/) | Node’s URL parser in a VGI worker |
| [Build a Rust-powered DuckDB table function with one prompt](https://query.farm/tutorials/duckdb-rust-table-function/) | ZIP metadata across multiple batches |

## Installation options

The [skills CLI](https://github.com/vercel-labs/skills) uses Node.js. To install a single skill for one agent, run one of these commands from your project.

```sh
npx skills add Query-farm/vgi-skills --skill vgi-worker --agent claude-code
npx skills add Query-farm/vgi-skills --skill orchard --agent codex
npx skills add Query-farm/vgi-skills --skill vgi-worker --agent cursor
```

Substitute any skill from the table above. Other agents include `github-copilot` and `opencode`. To pin a version, use `Query-farm/vgi-skills@<ref>`. See the [agent quickstart](https://query.farm/vgi/build-with-an-agent/) for more options.

Run the worker where the engine, VGI extension and language tools are available. Some connectors need service credentials. Orchard checks the [live catalog](https://query.farm/products/orchard/llms.txt) for current versions, deployment options and setup instructions. Installing these skills creates no account or deployment.

### Manual installation

Copy a complete folder from `skills/` into your project's skill directory. Each folder includes all of its runtime references and helpers.

| Agent | Project directory |
| --- | --- |
| Codex | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Cursor | `.cursor/skills/` |
| GitHub Copilot | `.github/skills/` |
| OpenCode | `.opencode/skills/` |

Use `$orchard` in Codex, `/orchard` in Claude Code, or ask your agent to use the `orchard` skill. The worker-building skill is invoked as `vgi-worker`. Restart/reload the agent if it does not discover a new skill. Cloud agents need the skill and toolchain inside their execution environment; a personal desktop install does not automatically travel with them.

### Native plugins

To install all four skills from Query Farm’s GitHub marketplace in Codex, run the following commands.

```sh
codex plugin marketplace add Query-farm/vgi-skills
codex plugin add vgi@query-farm
```

In Claude Code, use the plugin commands below.

```text
/plugin marketplace add Query-farm/vgi-skills
/plugin install vgi@query-farm
```

Claude plugin skills are namespaced: `/vgi:orchard`, `/vgi:vgi-worker`, `/vgi:vgi-test`, and `/vgi:vgi-package`. Cursor users can install the skills directly with the CLI above.

## Verification

From a clone of this repository, run this check with [uv](https://docs.astral.sh/uv/). It starts the example worker through the VGI extension and checks SQL results against `vgi-worker.json`. Review a project’s launcher and SQL before running its manifest.

```sh
uv run --python 3.14 --with duckdb==2.0.1 python \
  skills/vgi-worker/scripts/verify_worker.py \
  --project examples/python-double --output verification.json
```

The helper uses Python as a test driver; your worker can use any supported language. See [the manifest contract](skills/vgi-worker/references/testing.md). A compile/import check does not replace SQL verification.

Current fixtures and guidance use DuckDB 2.0.1 or Haybarn 2.0.1rc3 and VGI protocol 3.4; see [engine setup](skills/vgi-worker/references/engine.md). Python fixtures use Python 3.14 because SDK 0.55.2 fails SQL binding on Python 3.13; see [the compatibility note](skills/vgi-worker/references/python.md). Historical agent evaluation records keep their original versions and timings. Orchard uses its live connector runtime contract. Never silently replace an existing project's engine.

## Examples and compatibility

- [Photo catalog: a complete two-turn agent build](examples/photo-catalog/) — sample inputs, unchanged generated worker, SQL checks, and a portable runner
- [Shipping margins: one function to an actionable SQL report](examples/shipping-margin/) — fictional orders/rates with verified results
- [Python scalar fixture](examples/python-double/)
- [TypeScript scalar fixture](examples/typescript-double/) — run `npm ci` first
- [Agent-built TypeScript worker on stock DuckDB](examples/agent-duckdb-typescript-slugify/) — generated source and repeatable tests
- [Original Haybarn TypeScript example](examples/agent-typescript-slugify/) — also reverified on stock DuckDB
- [SDK versions and language references](skills/vgi-worker/references/languages.md)
- [SDK compatibility evidence on Haybarn](evals/compatibility.json)
- [Stock DuckDB checks of generated workers](evals/stock-duckdb.json)
- [Agent evaluation results](evals/RESULTS.md)
- [Website onboarding evaluation](evals/onboarding/README.md) — exact copyable requests, language selection, resumed conversations, and independent SQL checks
- [Starter-kit integration results](evals/STARTERS.md) — all six kit baselines plus fresh Codex/Python and Claude/TypeScript builds

SDK compatibility checks and agent evaluations are different measurements. Do not generalize a single successful run into a universal five-minute guarantee.

See [maintenance and evaluation notes](MAINTAINING.md#orchard-release-evaluation) for the Orchard comparison, its limitations, and instructions for running the test suites. [Report a problem](https://github.com/Query-farm/vgi-skills/issues) with your agent, engine version and a minimal example. Omit credentials and private data.
