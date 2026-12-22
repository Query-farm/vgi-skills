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

# Claude's public directory reviews the whole submitted folder. Keep this
# edition strictly instruction-only, independent of the full GitHub plugin.
directory = root / "claude-directory/vgi"
manifest = ".claude-plugin/plugin.json"
icon = ".claude-plugin/icon.png"
allowed = {"README.md", "LICENSE", manifest, icon}
allowed.update(f"skills/{skill.name}/SKILL.md" for skill in (root / "skills").iterdir() if skill.is_dir())
actual = {p.relative_to(directory).as_posix() for p in directory.rglob("*") if p.is_symlink() or p.is_file()}
for name in sorted(allowed - actual):
    errors.append(f"Claude directory missing file: {name}")
for name in sorted(actual - allowed):
    errors.append(f"Claude directory unexpected file: {name}")

text_bytes = 0
for name in sorted(allowed & actual):
    path = directory / name
    if path.is_symlink() or path.stat().st_mode & 0o111:
        errors.append(f"Claude directory requires regular non-executable files: {name}")
        continue
    if name == icon:
        if path.read_bytes() != (root / icon).read_bytes():
            errors.append("Claude directory icon differs from the reviewed plugin icon")
        continue
    text_bytes += path.stat().st_size
    text = path.read_text(encoding="utf-8")
    if "\x00" in text or text.startswith("#!"):
        errors.append(f"Invalid Claude directory text file: {name}")
    if name == manifest:
        info = json.loads(text)
        links = {
            "homepage", "repository", "privacyPolicyUrl", "termsOfServiceUrl",
            "documentationUrl", "supportUrl",
        }
        fields = links | {
            "name", "displayName", "version", "description", "author", "license",
            "icon", "keywords", "classification",
        }
        if set(info) != fields or info.get("author") != {"name": "Query Farm"}:
            errors.append("Unexpected Claude directory manifest fields")
        for key in links:
            url = info.get(key)
            if not isinstance(url, str) or not re.fullmatch(r"https://(?:query[.]farm|github[.]com)/[^\s]+", url):
                errors.append(f"Invalid Claude directory link: {key}")
        if info.get("icon") != f"./{icon}":
            errors.append("Claude directory listing must use the packaged icon")
        keywords = info.get("keywords")
        if not isinstance(keywords, list) or not keywords or not all(
            isinstance(word, str) and word.strip() for word in keywords
        ):
            errors.append("Expected nonempty Claude directory keywords")
        # The CLI leaves classification to the portal. Check the shape of our listing here.
        classification = info.get("classification")
        labels = {"work_department", "industry", "subject"}
        if not isinstance(classification, dict) or set(classification) != labels | {"object_acted_on"}:
            errors.append("Unexpected Claude directory classification fields")
        else:
            objects = classification["object_acted_on"]
            if not isinstance(objects, list) or not objects or not all(
                isinstance(label, str) and label.strip() for label in objects + [classification[k] for k in labels]
            ):
                errors.append("Expected nonempty Claude directory classification labels")
        for key in ("name", "version"):
            if info.get(key) != plugins["claude"][key]:
                errors.append(f"Claude directory plugin {key} differs from the full edition")
    if name.endswith("SKILL.md"):
        frontmatter = text.split("---\n", 2)
        if len(frontmatter) != 3 or frontmatter[0] or not re.fullmatch(
            rf"name: {re.escape(path.parent.name)}\ndescription: [^\n]+\n", frontmatter[1]
        ):
            errors.append(f"Expected only a matching skill name and description: {name}")
if text_bytes > 500 * 1024:
    errors.append("Claude directory text exceeds 500 KiB")

if errors:
    raise SystemExit("\n".join(errors))
print(f"Validated {len(list((root / 'skills').iterdir()))} portable skills, references, manifests, and shared files.")
