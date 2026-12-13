from __future__ import annotations

import importlib.util
from pathlib import Path


def _module():
    path = Path(__file__).parents[1] / "scripts" / "verify_skills.py"
    spec = importlib.util.spec_from_file_location("verify_skills", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_repository_has_all_strict_skills():
    verifier = _module()
    result = verifier.verify_repository(Path(__file__).parents[2])
    assert result["filesystem"]["status"] == "PASS", result["filesystem"]["errors"]
    assert set(result["expected_skills"]) == set(verifier.EXPECTED_SKILLS)
    assert result["grok_discovery"]["status"] in {"UNVERIFIED", "VERIFIED", "PARTIAL"}


def test_invalid_skill_frontmatter_and_sections_are_reported(tmp_path):
    verifier = _module()
    skill = tmp_path / "SKILL.md"
    skill.write_text("---\nname: Bad_Name\ndescription:\n---\n# body\n", encoding="utf-8")
    result = verifier.inspect_skill(skill, "expected-name")
    assert any("lowercase hyphenated" in error for error in result["errors"])
    assert any("description is empty" in error for error in result["errors"])
    assert any("missing required section" in error for error in result["errors"])


def test_duplicate_skill_names_are_detected(tmp_path):
    verifier = _module()
    root = tmp_path / "repo"
    (root / ".git").mkdir(parents=True)
    (root / ".agents" / "skills" / "orchestrate-governor").mkdir(parents=True)
    (root / ".grok" / "skills" / "other").mkdir(parents=True)
    (root / "AGENTS.md").write_text("Project Engineering Addendum: Shared Agent Skills\n", encoding="utf-8")
    body = "---\nname: duplicate-skill\ndescription: Duplicate test skill.\n---\n" + "\n".join(
        f"## {section}\ncontent" for section in verifier.REQUIRED_SECTIONS
    )
    (root / ".agents" / "skills" / "orchestrate-governor" / "SKILL.md").write_text(body, encoding="utf-8")
    (root / ".grok" / "skills" / "other" / "SKILL.md").write_text(body + "\nchanged\n", encoding="utf-8")
    result = verifier.verify_repository(root)
    assert "duplicate-skill" in result["duplicates"]
    assert result["filesystem"]["status"] == "FAIL"
