"""Read-only validator for a staged HackerRank solution ZIP.

The function reports official submission requirements separately from portability
recommendations. It never extracts or writes the candidate archive.
"""

from dataclasses import dataclass
from pathlib import PurePosixPath
import re
import struct
import sys
import zipfile


@dataclass(frozen=True)
class Finding:
    code: str
    severity: str
    requirement: str
    detail: str


OFFICIAL_REQUIRED = ("README.md", "evaluation/evaluation.md", "evaluation/usage_report.md")
DEPENDENCY_MANIFESTS = ("requirements.txt", "pyproject.toml", "Pipfile", "package.json", "Cargo.toml", "go.mod")
ENTRYPOINT_CANDIDATES = ("main.py", "src/main.py", "app.py", "run.py", "package.json", "Cargo.toml", "go.mod")
FORBIDDEN_DIRS = {"dataset", "node_modules", ".venv", "venv", "site-packages", "__pycache__", ".git"}
SECRET_PATTERNS = (
    re.compile(rb"\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(rb"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    re.compile(rb"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
    re.compile(rb"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"),
    re.compile(rb"(?i)(?:OPENAI_API_KEY|ANTHROPIC_API_KEY|API_KEY)\s*[:=]\s*['\"]?([A-Za-z0-9_./+=-]{20,})"),
)
PLACEHOLDER_WORDS = (b"placeholder", b"your_api_key", b"changeme", b"example_key", b"replace_me")


def _raw_member_names(path) -> list[str]:
    """Read central-directory names before zipfile normalizes separators."""

    try:
        with open(path, "rb") as handle:
            payload = handle.read()
    except OSError:
        return []
    names: list[str] = []
    marker = b"PK\x01\x02"
    offset = 0
    while True:
        index = payload.find(marker, offset)
        if index < 0 or index + 46 > len(payload):
            break
        name_length, extra_length, comment_length = struct.unpack_from("<HHH", payload, index + 28)
        start = index + 46
        end = start + name_length
        if end > len(payload):
            break
        raw = payload[start:end]
        try:
            names.append(raw.decode("utf-8"))
        except UnicodeDecodeError:
            names.append(raw.decode("cp437", errors="replace"))
        offset = end + extra_length + comment_length
    return names


def validate(path, *, required_paths=(), required_dependencies=(), require_entrypoint=True):
    findings = []
    def add(code, severity, requirement, detail):
        findings.append(Finding(code, severity, requirement, detail))

    try:
        archive = zipfile.ZipFile(path, "r")
    except (OSError, zipfile.BadZipFile) as exc:
        return [Finding("invalid_zip", "fail", "official", str(exc))]

    with archive:
        infos = archive.infolist()
        raw_names = _raw_member_names(path)
        names = [raw_names[index] if index < len(raw_names) else info.filename for index, info in enumerate(infos)]
        seen = set()
        normalized = set()
        regular = []
        for index, info in enumerate(infos):
            name = names[index]
            if "\\" in name:
                add("non_posix_path", "fail", "portability", name)
                continue
            if name.startswith("/") or re.match(r"^[A-Za-z]:", name):
                add("absolute_path", "fail", "official", name)
                continue
            path_obj = PurePosixPath(name)
            if any(part in {"..", ""} for part in name.split("/")[:-1]):
                add("path_traversal", "fail", "official", name)
                continue
            norm = str(path_obj)
            if name in seen or norm.casefold() in normalized:
                add("duplicate_member", "fail", "portability", name)
            seen.add(name)
            normalized.add(norm.casefold())
            if info.is_dir():
                continue
            regular.append(name)
            parts = {part.casefold() for part in path_obj.parts}
            if parts & FORBIDDEN_DIRS:
                if "dataset" in parts:
                    add("dataset_included", "fail", "official", name)
                else:
                    add("installed_or_cache_content", "fail", "official", name)
            base = path_obj.name.casefold()
            if base.endswith(".csv") and ("output" in base or "baseline" in base):
                add("generated_csv_included", "fail", "official", name)
            if base == ".env" or base.endswith((".pem", ".key", ".p12", ".pfx")):
                add("credential_file_included", "fail", "official", name)
            if base.endswith(".zip"):
                add("nested_archive", "fail", "official", name)
            try:
                payload = archive.read(info)
            except (OSError, RuntimeError, zipfile.BadZipFile) as exc:
                add("unreadable_member", "fail", "official", f"{name}: {exc}")
                continue
            for pattern in SECRET_PATTERNS:
                match = pattern.search(payload)
                if match:
                    secret = match.group(1) if match.lastindex else match.group(0)
                    lowered = secret.lower()
                    if not any(word in lowered for word in PLACEHOLDER_WORDS):
                        add("credential_like_value", "fail", "official", name)
                        break
        bad_member = archive.testzip()
        if bad_member:
            add("integrity_failure", "fail", "official", bad_member)

    members = set(regular)
    for item in (*OFFICIAL_REQUIRED, *required_paths):
        if item not in members:
            add("missing_required_file", "fail", "official", item)
    if not members.intersection(DEPENDENCY_MANIFESTS):
        add("missing_dependency_manifest", "fail", "official", "No recognized dependency declaration")
    for dependency in required_dependencies:
        if dependency not in members:
            add("missing_expected_dependency", "fail", "official", dependency)
    if require_entrypoint and not members.intersection(ENTRYPOINT_CANDIDATES):
        add("missing_entrypoint", "fail", "official", "No root or conventional application entry point")
    if not any("trace" in PurePosixPath(name).name.casefold()
               or any("trace" in part.casefold() for part in PurePosixPath(name).parts[:-1])
               for name in members if PurePosixPath(name).suffix.casefold() in {".json", ".jsonl", ".ndjson"}):
        add("missing_scored_traces", "fail", "official", "No scored agent trace files found")

    readme = ""
    try:
        with zipfile.ZipFile(path, "r") as archive:
            if "README.md" in archive.namelist():
                readme = archive.read("README.md").decode("utf-8", errors="replace").casefold()
    except (OSError, zipfile.BadZipFile):
        pass
    if readme and not any(word in readme for word in ("reproduce", "run command", "python", "setup")):
        add("reproduction_instructions_unclear", "review", "official", "README does not clearly describe setup and reproduction")
    try:
        with zipfile.ZipFile(path, "r") as archive:
            usage = archive.read("evaluation/usage_report.md").decode("utf-8", errors="replace").casefold()
        expected_terms = {
            "provider/model": ("provider", "model"),
            "model calls": ("call",),
            "input token counts": ("input", "token"),
            "output token counts": ("output", "token"),
            "overall token totals": ("total", "token"),
            "per-request token averages": ("average", "request", "token"),
            "estimated total cost": ("total", "cost"),
            "estimated cost per request": ("cost", "request"),
        }
        missing = [label for label, words in expected_terms.items() if not all(word in usage for word in words)]
        if missing:
            add("usage_report_incomplete", "fail", "official", ", ".join(missing))
    except (OSError, KeyError, zipfile.BadZipFile):
        pass
    return findings


def _self_test():
    """Small archive fixtures verify critical path and exclusion rules."""
    import tempfile
    from pathlib import Path

    required = {
        "README.md": "Setup and reproduce with python3 main.py",
        "main.py": "pass\n",
        "requirements.txt": "",
        "evaluation/evaluation.md": "synthetic",
        "evaluation/usage_report.md": "provider model calls input tokens output tokens total tokens average tokens per request estimated total cost estimated cost per request",
        "traces/synthetic-trace.json": "{}",
    }
    with tempfile.TemporaryDirectory() as folder:
        good_path = Path(folder) / "good.zip"
        with zipfile.ZipFile(good_path, "w") as zf:
            for name, value in required.items():
                zf.writestr(name, value)
        if any(f.severity == "fail" for f in validate(good_path)):
            raise AssertionError("valid portable archive rejected")
        bad_path = Path(folder) / "bad.zip"
        with zipfile.ZipFile(bad_path, "w") as zf:
            for name, value in required.items():
                zf.writestr(name, value)
            zf.writestr("../escape.txt", "bad")
            zf.writestr("output.csv", "case_id\nscored\n")
            zf.writestr("dataset/private.sqlite", "x")
        codes = {finding.code for finding in validate(bad_path)}
        if not {"path_traversal", "generated_csv_included", "dataset_included"} <= codes:
            raise AssertionError(f"unsafe archive not caught: {codes}")
    return 2


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        print(f"archive validator self-tests passed: {_self_test()}")
        raise SystemExit(0)
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 -m independent_verification.archive_validator ARCHIVE.zip")
    results = validate(sys.argv[1])
    for finding in results:
        print(f"{finding.severity.upper()} [{finding.requirement}] {finding.code}: {finding.detail}")
    if any(item.severity == "fail" for item in results):
        raise SystemExit(1)
    print("Archive passed all mandatory checks; review findings may remain.")
