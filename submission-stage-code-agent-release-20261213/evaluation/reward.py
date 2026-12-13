"""Internal reward. These weights are not HackerRank's official score."""

from __future__ import annotations

WEIGHTS = {
    "semantic": 0.15,
    "evidence": 0.20,
    "metrics": 0.20,
    "allocation": 0.15,
    "creative": 0.05,
    "comparison": 0.05,
    "uncertainty": 0.05,
    "structural": 0.15,
}


def _points(label: str | None) -> float | None:
    if label in {None, "NOT_APPLICABLE"}:
        return None
    if label == "PASS":
        return 1.0
    if label == "PARTIAL":
        return 0.5
    if label in {"FAIL", "ERROR"}:
        return 0.0
    return None


def score_reward(verdict: dict) -> dict:
    critical = verdict.get("allocation") == "FAIL" or verdict.get("structural") == "FAIL" or verdict.get("overall") == "ERROR"
    applicable = []
    for key, weight in WEIGHTS.items():
        points = _points(verdict.get(key if key != "evidence" else "structural"))
        if key == "uncertainty":
            points = 1.0 if verdict.get("semantic") == "PASS" else _points(verdict.get("semantic"))
        if points is None:
            continue
        applicable.append((weight, points))
    total_weight = sum(weight for weight, _points in applicable) or 1.0
    quality = sum(weight * points for weight, points in applicable) / total_weight
    if critical:
        return {"reward": -1.0, "optimizer_score": 0.0, "critical": True, "quality": round(quality, 4)}
    return {"reward": round(quality, 4), "optimizer_score": round(quality, 4), "critical": False, "quality": round(quality, 4)}
