"""Verify the repository-scoped Orchestrate skills and discovery evidence.

This verifier intentionally has no third-party dependencies.  It checks the
filesystem independently from the optional Grok/Codex harnesses and never
prints command output that might contain credentials.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


EXPECTED_SKILLS = (
    "orchestrate-governor",
    "semantic-contract",
    "constraint-compiler",
    "evidence-integrity",
    "mathematical-verification",
    "multimodal-grounding",
    "experiment-reasoning",
    "independent-evaluator",
    "failure-diagnosis",
    "agent-self-improvement",
    "regression-redteam",
    "submission-integrity",
    "obligation-synthesis",
    "comparison-taxonomy",
    "evaluator-calibration",
    "trace-and-cost-integrity",
)

REQUIRED_SECTIONS = (
    "Purpose",
    "Activation conditions",
    "Required inputs",
    "Mandatory procedure",
    "Prohibited practices",
    "Verification commands or evidence requirements",
    "Failure handling",
    "Completion criteria",
    "Relevant project source files",
)

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KNOWN_SKILL_ROOTS = (".agents/skills", ".grok/skills", ".cursor/skills", ".claude/skills")


def find_repo_root(start: Path) -> Path:
    """Find a checkout or self-contained submission archive root.

    Submission archives intentionally exclude ``.git``.  When an archive is
    extracted for an isolated skill-inventory check, ``AGENTS.md`` together
    with ``.agents/skills`` is the sufficient project identity; a Git metadata
    directory is not required for this read-only verifier.
    """

    start = start.resolve()
    candidates = (start, *start.parents)
    for candidate in candidates:
        if (candidate / ".git").exists() and (candidate / "AGENTS.md").is_file():
            return candidate
    for candidate in candidates:
        if (candidate / "AGENTS.md").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise FileNotFoundError(f"could not find repository root from {start}")


def _frontmatter(text: str) -> tuple[dict[str, str], list[str], str]:
    lines = text.splitlines()
    errors: list[str] = []
    if not lines or lines[0].strip() != "---":
        return {}, ["missing YAML frontmatter opener"], ""
    try:
        end = next(index for index, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration:
        return {}, ["missing YAML frontmatter closer"], ""
    values: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            errors.append(f"invalid frontmatter line: {line.strip()}")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key in values:
            errors.append(f"duplicate frontmatter key: {key}")
        values[key] = value
    return values, errors, "\n".join(lines[end + 1 :]).strip()


def inspect_skill(path: Path, expected_name: str | None = None) -> dict[str, Any]:
    result: dict[str, Any] = {
        "path": path.as_posix(),
        "expected_name": expected_name,
        "exists": path.is_file(),
        "errors": [],
    }
    if not path.is_file():
        result["errors"].append("missing SKILL.md")
        return result
    raw = path.read_bytes()
    result["sha256"] = hashlib.sha256(raw).hexdigest()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        result["errors"].append("SKILL.md is not UTF-8")
        return result
    frontmatter, errors, body = _frontmatter(text)
    result["frontmatter"] = {key: frontmatter.get(key, "") for key in ("name", "description")}
    result["errors"].extend(errors)
    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if not name:
        result["errors"].append("frontmatter name is missing")
    elif not NAME_RE.fullmatch(name) or len(name) > 64:
        result["errors"].append("name must be lowercase hyphenated and at most 64 characters")
    if not description:
        result["errors"].append("frontmatter description is empty")
    if expected_name and name != expected_name:
        result["errors"].append(f"frontmatter name {name!r} does not match directory {expected_name!r}")
    headings = {
        line.strip().lstrip("#").strip()
        for line in body.splitlines()
        if line.strip().startswith("#")
    }
    result["sections"] = {section: section in headings for section in REQUIRED_SECTIONS}
    result["errors"].extend(
        f"missing required section: {section}" for section in REQUIRED_SECTIONS if section not in headings
    )
    result["name"] = name
    return result


def _all_skill_files(root: Path) -> list[Path]:
    paths: list[Path] = []
    for relative in KNOWN_SKILL_ROOTS:
        folder = root / relative
        if folder.is_dir():
            paths.extend(path for path in folder.rglob("SKILL.md") if path.is_file())
    return sorted(set(paths))


def _run_safe(command: list[str], timeout: int = 8) -> dict[str, Any]:
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            env=None,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"status": "ERROR", "error_type": type(exc).__name__}
    return {"status": "OK" if completed.returncode == 0 else "ERROR", "returncode": completed.returncode}


def _json_names(value: Any, names: set[str]) -> set[str]:
    found: set[str] = set()
    if isinstance(value, dict):
        for key, item in value.items():
            if key in {"name", "skill_name", "skillName", "skill"} and isinstance(item, str) and item in names:
                found.add(item)
            found.update(_json_names(item, names))
    elif isinstance(value, list):
        for item in value:
            found.update(_json_names(item, names))
    return found


def grok_discovery(expected: set[str]) -> dict[str, Any]:
    executable = shutil.which("grok")
    if not executable:
        return {
            "status": "UNVERIFIED",
            "reason": "grok CLI is unavailable in this environment",
            "expected_skills_found": [],
        }
    version = _run_safe([executable, "--version"])
    try:
        completed = subprocess.run(
            [executable, "inspect", "--json"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {
            "status": "UNVERIFIED",
            "reason": f"grok inspect --json failed with {type(exc).__name__}",
            "version": version,
            "expected_skills_found": [],
        }
    try:
        payload = json.loads(completed.stdout)
    except json.JSONDecodeError:
        return {
            "status": "UNVERIFIED",
            "reason": "grok inspect --json did not return JSON",
            "version": version,
            "expected_skills_found": [],
        }
    found = sorted(_json_names(payload, expected))
    return {
        "status": "VERIFIED" if completed.returncode == 0 and found == sorted(expected) else "PARTIAL",
        "version": version,
        "expected_skills_found": found,
        "inspect_returncode": completed.returncode,
    }


def codex_discovery(root: Path, expected: set[str]) -> dict[str, Any]:
    executable = shutil.which("codex")
    paths = [root / ".agents" / "skills" / name / "SKILL.md" for name in expected]
    return {
        "status": "PATHS_VERIFIED_SELECTOR_UNVERIFIED" if executable else "UNVERIFIED",
        "executable_present": bool(executable),
        "expected_paths_present": all(path.is_file() for path in paths),
        "selector_evidence": "not exposed by this verifier; use /skills or $skill-name in Codex",
    }


def verify_repository(root: Path) -> dict[str, Any]:
    root = find_repo_root(root)
    skills_root = root / ".agents" / "skills"
    expected = set(EXPECTED_SKILLS)
    expected_results = [inspect_skill(skills_root / name / "SKILL.md", name) for name in EXPECTED_SKILLS]
    all_files = _all_skill_files(root)
    all_results = [inspect_skill(path) for path in all_files]
    by_name: dict[str, list[dict[str, Any]]] = {}
    for item in all_results:
        by_name.setdefault(item.get("name", ""), []).append(item)
    duplicates = {
        name: [item["path"] for item in rows]
        for name, rows in by_name.items()
        if name and len(rows) > 1
    }
    conflicts = {
        name: sorted({item.get("sha256") for item in rows})
        for name, rows in by_name.items()
        if name and len({item.get("sha256") for item in rows}) > 1
    }
    agents_text = (root / "AGENTS.md").read_text(encoding="utf-8") if (root / "AGENTS.md").is_file() else ""
    agent_errors = []
    if "Project Engineering Addendum: Shared Agent Skills" not in agents_text:
        agent_errors.append("AGENTS.md is missing the shared-skill addendum marker")
    agent_errors.extend(f"AGENTS.md does not reference {name}" for name in EXPECTED_SKILLS if name not in agents_text)
    filesystem_errors = [
        error
        for item in expected_results + all_results
        for error in item.get("errors", [])
    ]
    filesystem_errors.extend(agent_errors)
    filesystem_errors.extend(f"duplicate skill name: {name}" for name in duplicates)
    result = {
        "schema_version": 1,
        "repository_root": root.as_posix(),
        "expected_skills": list(EXPECTED_SKILLS),
        "skills": expected_results,
        "all_discovered_skill_files": [item["path"] for item in all_results],
        "duplicates": duplicates,
        "conflicts": conflicts,
        "agents_references": {name: name in agents_text for name in EXPECTED_SKILLS},
        "filesystem": {"status": "PASS" if not filesystem_errors else "FAIL", "errors": filesystem_errors},
        "codex_discovery": codex_discovery(root, expected),
        "grok_discovery": grok_discovery(expected),
    }
    result["status"] = "PASS" if result["filesystem"]["status"] == "PASS" else "FAIL"
    return result


def write_manifest(root: Path, result: dict[str, Any]) -> Path:
    manifest = root / ".agents" / "skill_manifest.json"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": result["schema_version"],
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "repository_root": result["repository_root"],
        "expected_skills": result["expected_skills"],
        "skills": result["skills"],
        "agents_references": result["agents_references"],
        "filesystem": result["filesystem"],
        "duplicates": result["duplicates"],
        "conflicts": result["conflicts"],
        "codex_discovery": result["codex_discovery"],
        "grok_discovery": result["grok_discovery"],
    }
    manifest.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--write-manifest", action="store_true")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()
    try:
        result = verify_repository(args.repo_root)
    except Exception as exc:  # Keep the CLI diagnostic safe and actionable.
        result = {"status": "FAIL", "filesystem": {"status": "FAIL", "errors": [type(exc).__name__]}}
    if args.write_manifest and result.get("repository_root"):
        manifest = write_manifest(Path(result["repository_root"]), result)
        result["manifest"] = manifest.as_posix()
    if args.as_json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"skill filesystem: {result.get('filesystem', {}).get('status', 'FAIL')}")
        print(f"grok discovery: {result.get('grok_discovery', {}).get('status', 'UNVERIFIED')}")
        print(f"codex discovery: {result.get('codex_discovery', {}).get('status', 'UNVERIFIED')}")
        for error in result.get("filesystem", {}).get("errors", []):
            print(f"ERROR: {error}")
        if result.get("manifest"):
            print(f"manifest: {result['manifest']}")
    return 0 if result.get("status") == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
