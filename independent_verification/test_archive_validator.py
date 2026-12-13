"""Read-only ZIP validator tests built only from temporary synthetic archives."""

import tempfile
import unittest
import zipfile
from pathlib import Path

from .archive_validator import validate


GOOD = {
    "README.md": "Setup and reproduce with python3 main.py",
    "main.py": "pass\n",
    "requirements.txt": "",
    "evaluation/evaluation.md": "one verdict per case",
    "evaluation/usage_report.md": "provider model calls input tokens output tokens total tokens average tokens per request estimated total cost estimated cost per request",
    "traces/synthetic-trace.json": "{}",
}


class ArchiveValidatorTests(unittest.TestCase):
    def archive(self, entries):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / "candidate.zip"
        with zipfile.ZipFile(path, "w") as zf:
            for name, body in entries:
                zf.writestr(name, body)
        return path

    def test_clean_required_archive_passes(self):
        path = self.archive(list(GOOD.items()))
        self.assertFalse([f for f in validate(path) if f.severity == "fail"])

    def test_backslash_absolute_traversal_and_duplicates_are_flagged(self):
        entries = list(GOOD.items()) + [("src\\bad.py", "x"), ("/absolute.py", "x"),
                                       ("../escape.py", "x"), ("main.py", "duplicate")]
        path = self.archive(entries)
        # Python's current zipfile writer normalizes backslashes in member
        # names. Mutate only the synthetic fixture's name bytes so the
        # validator's portability branch is exercised without touching any
        # production archive.
        payload = path.read_bytes().replace(b"src/bad.py", b"src\\bad.py")
        path.write_bytes(payload)
        codes = {f.code for f in validate(path)}
        self.assertTrue({"non_posix_path", "absolute_path", "path_traversal", "duplicate_member"} <= codes)

    def test_dataset_outputs_installed_dependencies_and_keys_are_flagged(self):
        entries = list(GOOD.items()) + [("dataset/private.sqlite", "x"), ("output.csv", "case_id\n"),
                                        ("node_modules/lib/a.js", "x"),
                                        ("src/config.py", "OPENAI_API_KEY=sk-" + "a" * 32)]
        codes = {f.code for f in validate(self.archive(entries))}
        self.assertTrue({"dataset_included", "generated_csv_included", "installed_or_cache_content",
                         "credential_like_value"} <= codes)

    def test_integrity_pass_is_checked(self):
        path = self.archive(list(GOOD.items()))
        with zipfile.ZipFile(path) as zf:
            self.assertIsNone(zf.testzip())
        self.assertFalse({f.code for f in validate(path)} & {"integrity_failure", "invalid_zip"})

    def test_incomplete_usage_report_is_rejected(self):
        entries = list(GOOD.items())
        entries = [(name, "provider=model; calls=1; input tokens=10" if name == "evaluation/usage_report.md" else body)
                   for name, body in entries]
        codes = {f.code for f in validate(self.archive(entries))}
        self.assertIn("usage_report_incomplete", codes)


if __name__ == "__main__":
    unittest.main()
