"""Build candidate Orchestrate artifacts without uploading or submitting them.

The package is assembled from a clean temporary staging tree.  Archive names
are written with POSIX separators, generated CSVs and private configuration
are excluded from ``code.zip``, and the selected scored run is recorded in the
candidate reports.  This script deliberately writes candidate-named files and
does not replace the preserved v1 release artifacts.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import tempfile
import zipfile
from pathlib import Path


DEFAULT_RUN_ID = "agent-release-20261213-v3"
EXCLUDED_NAMES = {
    ".env",
    "auth.json",
    "credentials.json",
    "config.toml",
}
EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    "node_modules",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_file(source: Path, stage: Path, archive_name: str) -> None:
    target = stage / Path(archive_name)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def copy_code_tree(root: Path, stage: Path, run_id: str) -> None:
    code_root = root / "code"
    for source in code_root.rglob("*"):
        if not source.is_file():
            continue
        relative = source.relative_to(code_root)
        parts = set(relative.parts)
        if parts & EXCLUDED_DIRS or source.name in EXCLUDED_NAMES:
            continue
        if any(part == "traces" for part in relative.parts):
            continue
        if source.suffix.lower() == ".csv":
            continue
        if relative.as_posix() in {
            "evaluation/evaluation.md",
            "evaluation/usage_report.md",
        }:
            continue
        copy_file(source, stage, relative.as_posix())

    scored_root = code_root / "traces" / "scored" / run_id
    if not scored_root.is_dir():
        raise FileNotFoundError(f"selected scored run is missing: {scored_root}")
    for source in (scored_root / "cases").glob("case_*.json"):
        copy_file(source, stage, f"traces/scored/{run_id}/cases/{source.name}")
    for filename in ("manifest.json", "INCOMPATIBLE_PRE_FIX.md"):
        source = scored_root / filename
        if source.is_file():
            copy_file(source, stage, f"traces/scored/{run_id}/{filename}")


def build_chat_candidate(root: Path, destination: Path) -> None:
    existing = root / "chat_transcript.zip"
    if not existing.is_file():
        raise FileNotFoundError(f"existing coding trace archive is missing: {existing}")
    with zipfile.ZipFile(existing) as archive:
        trace_payload = archive.read("agent-trace.zip")
    if destination.exists():
        destination.unlink()
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.write(root / "log.txt", "log.txt")
        archive.writestr("agent-trace.zip", trace_payload)


def build_candidate(root: Path, run_id: str, code_zip: Path, output_csv: Path, chat_zip: Path) -> dict:
    run_root = root / "code" / "traces" / "scored" / run_id
    source_output = run_root / "output.csv"
    source_evaluation = run_root / "evaluation.md"
    source_usage = run_root / "usage_report.md"
    for source in (source_output, source_evaluation, source_usage):
        if not source.is_file():
            raise FileNotFoundError(f"selected run artifact is missing: {source}")

    stage_path = Path(tempfile.mkdtemp(prefix=f"orchestrate-{run_id}-", dir=root))
    try:
        copy_code_tree(root, stage_path, run_id)
        copy_file(root / "AGENTS.md", stage_path, "AGENTS.md")
        copy_file(root / "README.md", stage_path, "challenge/README.md")
        copy_file(root / "SUBMISSION.md", stage_path, "challenge/SUBMISSION.md")
        copy_file(root / "problem_statement.md", stage_path, "challenge/problem_statement.md")
        env_example = root / ".env.example"
        if env_example.is_file():
            copy_file(env_example, stage_path, ".env.example")
        for skill in (root / ".agents" / "skills").glob("*/SKILL.md"):
            copy_file(skill, stage_path, skill.relative_to(root).as_posix())
        copy_file(source_evaluation, stage_path, "evaluation/evaluation.md")
        copy_file(source_usage, stage_path, "evaluation/usage_report.md")

        if code_zip.exists():
            code_zip.unlink()
        with zipfile.ZipFile(code_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for source in sorted(stage_path.rglob("*")):
                if source.is_file():
                    archive.write(source, source.relative_to(stage_path).as_posix())

        if output_csv.exists():
            output_csv.unlink()
        shutil.copy2(source_output, output_csv)
        build_chat_candidate(root, chat_zip)

        with zipfile.ZipFile(code_zip) as archive:
            names = [name for name in archive.namelist() if not name.endswith("/")]
        return {
            "run_id": run_id,
            "code_zip": str(code_zip),
            "code_zip_sha256": sha256(code_zip),
            "code_zip_bytes": code_zip.stat().st_size,
            "code_zip_members": len(names),
            "code_zip_backslash_members": sum("\\" in name for name in names),
            "code_zip_csv_members": [name for name in names if name.lower().endswith(".csv")],
            "skill_members": sum(name.startswith(".agents/skills/") and name.endswith("/SKILL.md") for name in names),
            "output_csv": str(output_csv),
            "output_csv_sha256": sha256(output_csv),
            "output_csv_bytes": output_csv.stat().st_size,
            "chat_zip": str(chat_zip),
            "chat_zip_sha256": sha256(chat_zip),
            "chat_zip_bytes": chat_zip.stat().st_size,
        }
    finally:
        shutil.rmtree(stage_path, ignore_errors=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--run-id", default=DEFAULT_RUN_ID)
    parser.add_argument("--code-zip", default="code-v3-candidate.zip")
    parser.add_argument("--output-csv", default="output-v3-candidate.csv")
    parser.add_argument("--chat-zip", default="chat_transcript-v3-candidate.zip")
    args = parser.parse_args()
    root = args.root.resolve()
    result = build_candidate(
        root,
        args.run_id,
        root / args.code_zip,
        root / args.output_csv,
        root / args.chat_zip,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
