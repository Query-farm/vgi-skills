# Maintaining the skills

## Design choices

One portable skill format supports several agents. Each skill is independently installable: the testing helper and essential references are copied into vgi-test by a checked sync script. Native plugin metadata is a thin distribution layer over the same folders.

Keep the entrypoints short. They describe the outcome, preserve the developer's language choice, and route to one language reference. Release-specific SDK pitfalls belong in those references. Deterministic verification and packaging belong in scripts so each agent does not need to reinvent them.

For Orchard, fetch the current connector contract rather than bundling release metadata. The first milestone is a real query returning the expected rows. Source compilation, unit tests, and transport tests are useful but cannot replace an engine integration test. The agent reports actual commands, versions, and failures. New projects ask for a language; existing projects retain their conventions.

The packaged example is a worker, not a new native DuckDB extension binary. Current guidance uses Stock DuckDB 2.0.1 or Haybarn 2.0.1rc3 and VGI protocol 3.4. Historical agent evaluation reports retain their original dependency pins and results. Current Python fixtures use Python 3.14 to avoid the SDK 0.55.2 binding failure on Python 3.13. Check the selected engine’s VGI build for the relevant version and platform. Stock DuckDB uses the signed query_farm repository; Haybarn uses community.

## Release checks

1. Check each SDK's published version and runtime requirements. Update only the affected language reference; do not copy repository-main APIs into a pinned-release recipe.
2. Run the fixture SQL checks and helper tests. Use `scripts/sync_shared.py`, `scripts/validate.py`, and the native plugin validator.
3. For behavior changes, run fresh native agent evaluations with independent assertions. Include the relevant language and a no-skill baseline when evaluating whether guidance helps. Preserve failures and harness exclusions in the report.
4. Recheck portable installation in a disposable project. Keep install compatibility separate from live-agent execution results.
5. Review the sanitized results, release notes, skill metadata, and website evidence together. Never publish raw agent event logs or account-specific paths.

The website imports reviewed results with `scripts/sync-vgi-agent-evidence.mjs` in query-farm-astro. Updating the skills does not silently rewrite marketing claims. Remeasure any timing claim after a material toolchain or workflow change.

## Reference practices

- [Agent Skills specification](https://agentskills.io/specification): portable SKILL.md metadata and supporting resources.
- [Agent Skills authoring guidance](https://agentskills.io/skill-creation/best-practices): focused instructions and progressive disclosure.
- [Codex skills](https://developers.openai.com/codex/skills/): discovery, explicit invocation, and optional UI metadata.
- [Claude Code skills](https://code.claude.com/docs/en/skills): portable skill folders, invocation, and supporting files.
- [Claude Code plugins](https://code.claude.com/docs/en/plugins): distribution without duplicating the skill's implementation.
- [Skills CLI](https://github.com/vercel-labs/skills): project installation for multiple coding agents.

The evaluation harness is an exploratory development tool. It uses the locally configured models and shared caches; it is not a controlled model benchmark. Current recorded coverage and limitations are in [evals/RESULTS.md](evals/RESULTS.md).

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

## Marketplace release

Keep the plugin version aligned in the root Claude Code, Codex and Cursor manifests. Version the Claude directory edition independently. The GitHub marketplace and portable installers use the full editions under `skills/`. Check the public installation in a disposable project with a fresh agent session.

For the [Claude directory](https://claude.ai/directory/manage), select the repository `Query-farm/vgi-skills`, branch `main`, plugin folder **`claude-directory/vgi`**. The repository root includes executable helpers, example applications and package manifests outside the scope of the community submission. The folder is a self-contained plugin with four instruction-only skills. Keep their guidance current when a portable workflow changes. They rely on existing project tools and contain no bundled helpers. Preserve this distinction when updating either edition.

Keep the directory skills self-contained. Put external links in the listing manifest. Use local fixtures for service examples and leave checks that need downloads, account access or machine changes as plans.

When refreshing the [bundled index](claude-directory/vgi/skills/orchard/references/connectors.md), compare the identifiers and names with the [Orchard catalog](https://query.farm/products/orchard/api/v1/connectors.json). Update the snapshot date from `generatedAt` and summarize capabilities as short topics. Keep one row per identifier in alphabetical order. Review changes before committing. The installed skill reads only the bundled copy.

Validate a clean checkout before each submission.

```sh
python3 scripts/validate.py
claude plugin validate claude-directory/vgi --profile directory --strict
```

The local profile covers a subset of the portal checks. Run validation in the Claude portal against the submitted folder and current commit before requesting review.

[Cursor](https://cursor.com/marketplace/publish) uses the repository root. For the [OpenAI plugin dashboard](https://platform.openai.com/plugins), build the skills-only ZIP from the release commit. It includes the local execution setting because the SQL checks start worker processes on the developer's machine.

```sh
mkdir -p dist
git archive --format=zip -o dist/vgi-openai.zip HEAD .codex-plugin/plugin.json assets/vgi.png skills LICENSE
unzip -t dist/vgi-openai.zip
```

Check that the upload contains the correct release version, icons and exactly four skills. GitHub releases and marketplace reviews are separate steps.
