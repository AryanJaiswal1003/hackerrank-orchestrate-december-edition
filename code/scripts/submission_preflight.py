"""Read-only preflight checks for the three Orchestrate upload artifacts.

This script does not generate, rewrite, upload, or submit any artifact.  It
checks the repository state against the participant-facing contract and the
public December 2026 upload limit (50 MB per file, checked conservatively as
50,000,000 bytes).  A missing artifact is a
release blocker, not a reason to synthesize a placeholder.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import zipfile
from pathlib import Path


# The public instructions say 50 MB; use the conservative decimal boundary.
MAX_UPLOAD_BYTES = 50_000_000
OUTPUT_HEADER = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]
JSON_COLUMNS = {
    "allocations_json",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
}
SECRET_BYTES = [
    re.compile(rb"sk-[A-Za-z0-9]{30,}"),
    re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(rb"xox[baprs]-[A-Za-z0-9-]{20,}"),
]
FORBIDDEN_ARCHIVE_NAMES = {
    ".env",
    "auth.json",
    "config.toml",
    "credentials.json",
}


class Preflight:
    def __init__(
        self,
        root: Path,
        *,
        output_csv: str = "output.csv",
        code_zip: str = "code.zip",
        chat_zip: str = "chat_transcript.zip",
        evaluation: str = "code/evaluation/evaluation.md",
        usage: str = "code/evaluation/usage_report.md",
    ) -> None:
        self.root = root
        self.output_csv = output_csv
        self.code_zip = code_zip
        self.chat_zip = chat_zip
        self.evaluation = evaluation
        self.usage = usage
        self.results: list[tuple[str, str, str]] = []

    def add(self, name: str, status: str, detail: str) -> None:
        self.results.append((name, status, detail))

    def require_file(self, relative: str) -> Path | None:
        path = self.root / relative
        if not path.is_file():
            self.add(relative, "BLOCKED", "required file is missing")
            return None
        size = path.stat().st_size
        if size > MAX_UPLOAD_BYTES:
            self.add(
                relative,
                "BLOCKED",
                f"{size} bytes exceeds the 50 MiB upload limit",
            )
        else:
            self.add(relative, "PASS", f"present; {size} bytes")
        return path

    def check_output(self, path: Path) -> None:
        requests_path = self.root / "dataset" / "marketing_requests.csv"
        try:
            with path.open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
                header = list(rows[0].keys()) if rows else []
        except (OSError, UnicodeError, csv.Error) as exc:
            self.add("output.csv contract", "BLOCKED", f"cannot read CSV: {exc}")
            return

        if header != OUTPUT_HEADER:
            self.add("output.csv header", "BLOCKED", f"got {header!r}")
        else:
            self.add("output.csv header", "PASS", "exact published header")

        try:
            with requests_path.open("r", encoding="utf-8", newline="") as handle:
                request_rows = list(csv.DictReader(handle))
        except (OSError, UnicodeError, csv.Error) as exc:
            self.add("scored request coverage", "BLOCKED", f"cannot read requests: {exc}")
            return

        expected_ids = [row["case_id"] for row in request_rows]
        actual_ids = [row.get("case_id", "") for row in rows]
        if len(rows) != len(expected_ids) or set(actual_ids) != set(expected_ids) or len(set(actual_ids)) != len(actual_ids):
            self.add(
                "scored request coverage",
                "BLOCKED",
                f"{len(rows)} output rows for {len(expected_ids)} requests; IDs are not an exact unique match",
            )
        else:
            self.add("scored request coverage", "PASS", f"{len(rows)} unique request IDs")

        invalid_json: list[str] = []
        for row_number, row in enumerate(rows, start=2):
            for column in JSON_COLUMNS:
                try:
                    value = json.loads(row[column])
                except (KeyError, TypeError, json.JSONDecodeError):
                    invalid_json.append(f"row {row_number} {column}")
                    continue
                if not isinstance(value, list):
                    invalid_json.append(f"row {row_number} {column} is not an array")
        if invalid_json:
            self.add("output.csv JSON cells", "BLOCKED", "; ".join(invalid_json[:5]))
        else:
            self.add("output.csv JSON cells", "PASS", "all populated JSON columns are arrays")

    def check_code_zip(self, path: Path) -> None:
        self._check_zip_integrity("code.zip", path)
        if not path.is_file():
            return
        try:
            with zipfile.ZipFile(path) as archive:
                names = [name for name in archive.namelist() if not name.endswith("/")]
                normalized = {
                    name.replace("\\", "/")[2:] if name.replace("\\", "/").startswith("./") else name.replace("\\", "/")
                    for name in names
                }
                backslash_paths = [name for name in names if "\\" in name]
                forbidden = [name for name in normalized if Path(name).name.lower() in FORBIDDEN_ARCHIVE_NAMES]
                nested_archives = [name for name in normalized if name.lower().endswith(".zip")]
                generated_csvs = [
                    name
                    for name in normalized
                    if name.lower().endswith(".csv")
                    and (
                        Path(name).name.lower().startswith("output")
                        or "baseline" in name.lower()
                        or "scored" in name.lower()
                    )
                ]
                missing = [name for name in ("evaluation/evaluation.md", "evaluation/usage_report.md") if name not in normalized]
                skill_files = [name for name in normalized if name.startswith(".agents/skills/") and name.endswith("/SKILL.md")]
                expected_skill_count = len(list((self.root / ".agents" / "skills").glob("*/SKILL.md")))
                secret_hits: list[str] = []
                for name in names:
                    payload = archive.read(name)
                    if any(pattern.search(payload) for pattern in SECRET_BYTES):
                        secret_hits.append(name)
                details: list[str] = []
                if backslash_paths:
                    details.append(f"nonportable backslash paths: {backslash_paths[:3]}")
                if forbidden:
                    details.append(f"credential-like files: {forbidden[:3]}")
                if nested_archives:
                    details.append(f"nested archives: {nested_archives[:3]}")
                if generated_csvs:
                    details.append(f"generated CSV members: {generated_csvs[:3]}")
                if missing:
                    details.append(f"missing required report paths: {missing}")
                if expected_skill_count and len(skill_files) != expected_skill_count:
                    details.append(f"skill inventory incomplete: archive has {len(skill_files)}, repository has {expected_skill_count}")
                if "AGENTS.md" not in normalized:
                    details.append("missing AGENTS.md required by the isolated skill inventory check")
                if secret_hits:
                    details.append(f"possible secret-bearing files: {secret_hits[:3]}")
                if details:
                    self.add("code.zip contents", "BLOCKED", "; ".join(details))
                else:
                    self.add("code.zip contents", "PASS", f"{len(names)} files; required reports and exclusions checked")
                try:
                    usage_text = archive.read("evaluation/usage_report.md").decode("utf-8")
                except (KeyError, UnicodeDecodeError):
                    usage_text = ""
                usage_checks = {
                    "provider/model": bool(re.search(r"provider.*model|model.*provider", usage_text, re.I)),
                    "per-request cost": bool(re.search(r"per request.*cost|cost.*per request", usage_text, re.I)),
                    "per-case usage": bool(re.search(r"case_\d+.*tokens|case_\d+.*cost", usage_text, re.I)),
                }
                missing_usage = [name for name, present in usage_checks.items() if not present]
                if missing_usage:
                    self.add("code.zip usage report", "BLOCKED", f"missing explicit fields: {missing_usage}")
                else:
                    self.add("code.zip usage report", "PASS", "provider/model, per-request cost, and per-case usage fields present")
        except (OSError, zipfile.BadZipFile) as exc:
            self.add("code.zip contents", "BLOCKED", f"cannot inspect archive: {exc}")

    def check_chat_zip(self, path: Path) -> None:
        self._check_zip_integrity("chat_transcript.zip", path)
        if not path.is_file():
            return
        try:
            with zipfile.ZipFile(path) as archive:
                names = sorted(name for name in archive.namelist() if not name.endswith("/"))
                expected = ["agent-trace.zip", "log.txt"]
                if names != expected:
                    self.add("chat_transcript.zip contents", "BLOCKED", f"root files are {names!r}, expected {expected!r}")
                else:
                    self.add("chat_transcript.zip contents", "PASS", "exact required root files")
        except (OSError, zipfile.BadZipFile) as exc:
            self.add("chat_transcript.zip contents", "BLOCKED", f"cannot inspect archive: {exc}")

    def _check_zip_integrity(self, name: str, path: Path) -> None:
        if not path.is_file():
            return
        try:
            with zipfile.ZipFile(path) as archive:
                bad = archive.testzip()
        except (OSError, zipfile.BadZipFile) as exc:
            self.add(f"{name} integrity", "BLOCKED", f"invalid archive: {exc}")
            return
        if bad is None:
            self.add(f"{name} integrity", "PASS", "ZIP test passed")
        else:
            self.add(f"{name} integrity", "BLOCKED", f"corrupt member: {bad}")

    def run(self) -> int:
        output = self.require_file(self.output_csv)
        if output is not None:
            self.check_output(output)

        for relative in (self.code_zip, self.chat_zip):
            path = self.require_file(relative)
            if relative == self.code_zip and path is not None:
                self.check_code_zip(path)
            if relative == self.chat_zip and path is not None:
                self.check_chat_zip(path)

        for relative in (self.evaluation, self.usage, "log.txt"):
            path = self.root / relative
            if not path.is_file() or path.stat().st_size == 0:
                self.add(relative, "BLOCKED", "required release content is missing or empty")
            else:
                self.add(relative, "PASS", f"present; {path.stat().st_size} bytes")

        blocked = 0
        for name, status, detail in self.results:
            print(f"{status:7} {name}: {detail}")
            blocked += status == "BLOCKED"
        print(f"SUMMARY: {'BLOCKED' if blocked else 'PASS'}; blocked_checks={blocked}; checks={len(self.results)}")
        return 1 if blocked else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output-csv", default="output.csv")
    parser.add_argument("--code-zip", default="code.zip")
    parser.add_argument("--chat-zip", default="chat_transcript.zip")
    parser.add_argument("--evaluation", default="code/evaluation/evaluation.md")
    parser.add_argument("--usage", default="code/evaluation/usage_report.md")
    args = parser.parse_args(argv)
    return Preflight(
        args.root.resolve(),
        output_csv=args.output_csv,
        code_zip=args.code_zip,
        chat_zip=args.chat_zip,
        evaluation=args.evaluation,
        usage=args.usage,
    ).run()


if __name__ == "__main__":
    sys.exit(main())
