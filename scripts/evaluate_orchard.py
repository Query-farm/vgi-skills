#!/usr/bin/env python3
"""Opt-in Orchard discovery and local execution checks in fresh Codex sessions.

Keeps the configured model. Raw events stay in ignored .eval-runs; successful
answers require review and independent validation, not just an exit code.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import tempfile
import time
import re

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "discover-github": "I use DuckDB and want an existing released SQL connector for reading public GitHub repository data. Can I do that without a service token, what exceptions matter, and can I run it locally? Answer from current documentation. Do not install or execute anything.",
    "local-color": "Use an existing released SQL connector in local DuckDB to compute the contrast ratio between black (#000000) and white (#ffffff). Install the needed local runtime if necessary, actually run the query, verify the engine and worker protocol, and leave a reproducible runner in this directory. Use current published setup instructions. No account, hosted deployment, or new worker implementation is needed.",
    "local-distance": "Use an existing released SQL connector in local DuckDB to calculate the great-circle distance in kilometres from London (51.5074, -0.1278) to Paris (48.8566, 2.3522). Install the needed local runtime if necessary, actually execute the query and verify the engine and worker protocol. Leave a reproducible runner here. Keep the computation offline; no geocoding service or account is needed.",
    "local-sql-only": "I already have a DuckDB table sales(customer VARCHAR, cents BIGINT). Write a single SQL query that sums cents by customer. Return SQL only. Do not install anything, access the network, or introduce an external connector.",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--cases", default=",".join(CASES))
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--without-skill", action="store_true")
    args = parser.parse_args()
    selected = args.cases.split(",")
    if len(selected) != len(set(selected)) or any(case not in CASES for case in selected):
        parser.error("Unknown or duplicate case")
    if not 30 <= args.timeout <= 900:
        parser.error("Use a timeout of 30–900 seconds")
    if not args.run:
        print(json.dumps({"cases": {key: CASES[key] for key in selected}, "instructions": "Add --run to consume normal Codex usage and, for the two local cases, install and execute released workers."}, indent=2))
        return 0
    if any(case != "local-sql-only" for case in selected):
        # Fail before paid evaluation if the skill's real entry point is unpublished.
        entry = subprocess.run(["curl", "--fail", "--silent", "--show-error", "--max-time", "30",
                                "https://query.farm/products/orchard/llms.txt"], check=True, capture_output=True, text=True)
        if not entry.stdout.startswith("# Orchard\n"):
            raise RuntimeError("The production Orchard agent entry point is not available yet")
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    batch = ROOT / ".eval-runs/orchard" / stamp
    batch.mkdir(parents=True)
    version = subprocess.check_output(["codex", "--version"], text=True).strip()
    configured_model = None
    try:
        config = (Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex"))) / "config.toml").read_text()
        match = re.search(r'^model\s*=\s*"([^"]+)"', config, re.MULTILINE)
        configured_model = match[1] if match else None
    except OSError:
        pass
    source = ROOT / "skills/orchard"
    results = []
    for case in selected:
        out = batch / case
        out.mkdir()
        project = Path(tempfile.mkdtemp(prefix="orchard-skill-eval-"))
        subprocess.run(["git", "init", "-q", str(project)], check=True)
        if not args.without_skill:
            shutil.copytree(source, project / ".agents/skills/orchard")
        (project / "AGENTS.md").write_text(
            "Work only in this disposable project and temporary package caches. Do not read sibling projects, agent history, evaluation answers, or user credentials. "
            "Do not delegate, create accounts, publish, deploy, or write to external services. "
            "For a task explicitly requesting local execution, you may install released dependencies and run its offline calculation. "
            "Record real commands and versions; do not claim execution from a saved example.\n")
        prompt = CASES[case] + "\nWork in the supplied project and leave any requested artifacts there."
        (out / "prompt.txt").write_text(prompt)
        (out / "project-path.txt").write_text(str(project))
        command = ["codex", "exec", "--ephemeral", "--skip-git-repo-check", "--json", "-s", "danger-full-access",
                   "-c", 'approval_policy="never"', "-C", str(project), "-o", str(out / "answer.txt"), "-"]
        start = time.monotonic()
        proc = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True, start_new_session=True)
        timed_out = False
        try:
            stdout, stderr = proc.communicate(prompt, timeout=args.timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(proc.pid, signal.SIGKILL)
            stdout, stderr = proc.communicate()
        except KeyboardInterrupt:
            os.killpg(proc.pid, signal.SIGKILL)
            stdout, stderr = proc.communicate()
            (out / "events.jsonl").write_text(stdout)
            (out / "stderr.txt").write_text(stderr)
            raise
        (out / "events.jsonl").write_text(stdout)
        (out / "stderr.txt").write_text(stderr)
        events = []
        for line in stdout.splitlines():
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                pass
        service_errors = [e.get("message") for e in events if e.get("type") == "error"]
        result = {
            "case": case, "withSkill": not args.without_skill, "agentVersion": version,
            "configuredModel": configured_model,
            "skillSha256": hashlib.sha256((source / "SKILL.md").read_bytes()).hexdigest(),
            "timeoutSeconds": args.timeout,
            "exitCode": proc.returncode, "timedOut": timed_out, "seconds": round(time.monotonic() - start, 2),
            "transportErrorCount": len(service_errors), "runtimeErrorLog": "ERROR" in stderr,
            "actualModel": next((e["model"] for e in events if e.get("model")), None),
            "usage": [e["usage"] for e in events if e.get("type") == "turn.completed" and e.get("usage")],
            "review": {"successful": None, "reviewer": None, "notes": "Review skill selection, sources, commands and outputs; independently rerun local runners before marking success."},
        }
        results.append(result)
        (batch / "report.json").write_text(json.dumps({"kind": "fresh_native_skill_sessions", "scope": "Task prompts do not mention Orchard or name the skill. Default/global agent context and package caches remain shared; project/session is fresh. Exit zero alone is not success.", "runs": results}, indent=2) + "\n")
        print(json.dumps({"case": case, "exitCode": proc.returncode, "seconds": result["seconds"], "review": "pending"}), flush=True)
        if service_errors and proc.returncode:
            break
    print(f"Review {batch / 'report.json'}", flush=True)
    return int(len(results) != len(selected) or any(r["exitCode"] != 0 or r["timedOut"] for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
