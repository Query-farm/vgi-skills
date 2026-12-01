# VGI skills

Use released [Orchard connectors](https://query.farm/products/orchard/) from DuckDB or Haybarn with your coding agent. For a custom integration, build, test, and package [VGI workers](https://query.farm/vgi/) in **Python, TypeScript, Go, Rust, Java, or C#**.

This repository is the portable source for four independently installable skills:

| Skill | Use it to |
| --- | --- |
| `orchard` | Find a released connector, choose deployment, configure credentials, and verify its SQL |
| `vgi-worker` | Create or extend a worker, run it, verify SQL results, and repair implementation failures |
| `vgi-test` | Diagnose and test an existing worker through a real SQL engine |
| `vgi-package` | Prepare a local distribution artifact, integrity manifest, and runtime instructions |

For a new project, the builder asks which language you want if you have not already chosen one. Existing projects keep their language and tooling.

New workers start from the matching [Query Farm starter kit](skills/vgi-worker/references/starters.md), with its working examples, metadata, dependency locks, and `make check` suite. The skill adapts that project to your request and also verifies stock DuckDB when requested. It creates the worker locally; a GitHub repository or deployment is optional.

## Installation

Use the portable [skills CLI](https://github.com/vercel-labs/skills) from your project directory:

```sh
npx skills add Query-farm/vgi-skills --skill orchard
```

Select your coding agent when prompted, or pass `--agent codex`, `--agent claude-code`, `--agent cursor`, `--agent github-copilot`, or `--agent opencode`. To build a connector, select `--skill vgi-worker`. Install all four skills by omitting `--skill`. Pin a release or commit using `Query-farm/vgi-skills@<ref>`.

### Query with Orchard

Ask your agent to use the `orchard` skill, for example:

```text
Use the orchard skill to find a released connector for my data source,
run it locally with DuckDB, and verify a small query. Ask for missing
credentials or input files only when they are needed.
```

The skill reads current releases, exact signatures, credentials and hosting availability from Orchard's published Markdown and JSON resources. It supports local execution, self-hosting and Query Farm hosting where offered. The current Orchard runtime is **engine 2.0.1 with VGI protocol 3.4**; the live connector contract remains the source of truth. Installing the skill does not create an account or deployment.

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

The same skills are packaged for Codex and Claude Code:

```sh
codex plugin marketplace add Query-farm/vgi-skills
codex plugin add vgi@query-farm
```

In Claude Code:

```text
/plugin marketplace add Query-farm/vgi-skills
/plugin install vgi@query-farm
```

Claude plugin skills are namespaced: `/vgi:orchard`, `/vgi:vgi-worker`, `/vgi:vgi-test`, and `/vgi:vgi-package`. For a local pre-release check use `claude --plugin-dir /path/to/vgi-skills`.

## Start a worker

Choose your language and describe the SQL capability:

```text
Use the vgi-worker skill. Build a TypeScript VGI worker that exposes
demo.main.slugify(VARCHAR). Normalize accented Latin text, lowercase it,
replace punctuation and spaces with hyphens, and preserve SQL NULL.
Run it locally through stock DuckDB and leave repeatable tests and the exact
ATTACH and SELECT statements. Do not deploy it.
```

Substitute any supported language. The [website quickstart](https://query.farm/vgi/build-with-an-agent/) has installation help and copyable requests for APIs, local data, and existing libraries. Name your language in the request, or let the agent ask before it writes code.

## Verification

The shared verifier consumes a project-local `vgi-worker.json`, starts the worker through the actual VGI extension, and checks expected SQL results:

```sh
uv run --with duckdb==2.0.1 python \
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

## Orchard release evaluation

The [paired documentation record](evals/orchard/2026-12-01-docs-vs-skill.json) compares current agent references with the same references plus the installed skill. A later native setup check invalidated the Stripe answers in both conditions: the original result is 3/4 per condition. SQL `getenv()` is unavailable in both engines. The original answers and superseded reviews remain in the record. Among the three successful pairs, requests were 8 versus 9 and median time was 35.73 versus 36.88 seconds; no efficiency improvement is established. The [credential fix and fresh Stripe pair](evals/orchard/2026-12-01-credential-correction.json) passed in both conditions. Parameter-bound secret creation was separately verified with a dummy key on DuckDB and Haybarn 2.0.1 and protocol 3.4.0; no live Stripe query was executed.

The [native release record](evals/orchard/2026-12-01-native.json) separately covers automatic discovery, actual Color and distance queries, an unrelated SQL task, portable installation, and runtime compatibility. It preserves the initial five-minute session timeouts and fresh retries. Local runners are independently executed and their engine, protocol, result values and types checked. Live-agent behavior was evaluated in Codex; installation into another agent's directory is not a claim of equivalent native behavior.

Run fresh native trials with the configured Codex model:

```sh
python3 scripts/evaluate_orchard.py --run
```

The default per-session deadline is ten minutes; override it with `--timeout`. Prompts do not name Orchard or invoke the skill. The two local execution cases install released packages and execute offline calculations in disposable projects. Raw traces remain under ignored `.eval-runs/`; review answers and independently rerun artifacts before assigning success. Shared global agent context and package caches make these exploratory checks, not controlled reliability or latency benchmarks.

## Development

```sh
uv run --with duckdb==2.0.1 python -m unittest discover -s tests -v
python3 scripts/validate.py
claude plugin validate . --strict
```

`vgi-test` ships its own verifier and references so it works when installed alone. After editing the canonical copies under `vgi-worker`, run `python3 scripts/sync_shared.py`; validation checks they match.

To evaluate a skill with an installed, authenticated coding agent:

```sh
python3 scripts/evaluate.py --agent codex --case python-build
python3 scripts/evaluate.py --agent claude --case typescript-build
python3 scripts/evaluate.py --agent claude --case shipping-report
python3 scripts/evaluate.py --agent claude --case typescript-build --without-skill
```

These commands invoke real agent sessions and consume normal account usage. They create disposable projects under `.eval-runs/`, retain prompts/logs/results, impose a deadline, and independently verify generated workers. The harness uses the agent's configured/default model; it does not select a model. Additional cases cover language choice, repair, and packaging. Keep raw account-specific logs out of published results.

The [onboarding harness](evals/onboarding/README.md) separately tests the short website requests without preselecting a language in the opening turn. It resumes the same agent session with the developer's answer and verifies the resulting worker against independent expectations.

### Verified integration build

[GitHub releases + local inventory](examples/agent-github-releases/) was generated by Codex in an interactive session. It includes the API worker, paginated HTTP fixtures, SQL tests, a live-query runner, and the captured result. The fictional inventory is labeled; live API calls are separate from deterministic CI.
