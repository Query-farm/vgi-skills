#!/usr/bin/env python3
"""Validate portable package structure, local references, and shared copies."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1]
errors = []
for skill in sorted((root / "skills").iterdir()):
    source = skill / "SKILL.md"
    text = source.read_text()
    if not text.startswith("---\n") or f"name: {skill.name}\n" not in text or "description: " not in text:
        errors.append(f"Invalid skill metadata: {source}")
    if len(text.splitlines()) > 500:
        errors.append(f"Skill entrypoint too long: {source}")
    for page in skill.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", page.read_text()):
            if "://" not in target and not target.startswith("#") and not (page.parent / target.split("#")[0]).exists():
                errors.append(f"Missing reference: {page}: {target}")
for relative in ["scripts/verify_worker.py", "references/testing.md", "references/engine.md"]:
    if (root / "skills/vgi-worker" / relative).read_bytes() != (root / "skills/vgi-test" / relative).read_bytes():
        errors.append(f"Shared file drift: {relative}; run scripts/sync_shared.py")
# Keep the native clients on one release of the same skills.
plugins = {
    client: json.loads((root / f".{client}-plugin/plugin.json").read_text())
    for client in ("claude", "codex", "cursor")
}
for key in ("name", "version"):
    if len({manifest[key] for manifest in plugins.values()}) != 1:
        errors.append(f"Plugin {key} differs across clients")
for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
    entries = json.loads((root / path).read_text())["plugins"]
    if not any(item["name"] == plugins["claude"]["name"] for item in entries):
        errors.append(f"Plugin missing from {path}")
for client in ("cursor", "codex"):
    if (root / plugins[client]["skills"]).resolve() != (root / "skills").resolve():
        errors.append(f"{client} must use the shared skills directory")

listing = plugins["codex"]["interface"]
for key, limit in {"displayName": 30, "shortDescription": 30, "longDescription": 4000}.items():
    if not 0 < len(listing[key]) <= limit:
        errors.append(f"Invalid OpenAI listing length for {key}")
prompts = listing["defaultPrompt"]
if len(prompts) > 3 or any(not 0 < len(prompt) <= 128 for prompt in prompts):
    errors.append("OpenAI accepts up to three starter prompts of at most 128 characters each")
for icon in (listing["logo"], listing["composerIcon"], plugins["cursor"]["logo"]):
    if not (root / icon).is_file():
        errors.append(f"Missing plugin artwork: {icon}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"Validated {len(list((root / 'skills').iterdir()))} portable skills, references, manifests, and shared files.")
