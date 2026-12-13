"""Inspect a real local asset. Observations come back only after a file is opened."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from uuid import uuid4

from config import Settings
from data_access.archive import CampaignArchive
from providers.vision import complete_vision


def inspect_case_media(
    settings: Settings,
    archive: CampaignArchive,
    placements,
    segments_by_ad: dict[str, float],
    calls: list[dict] | None = None,
) -> list[dict]:
    observations = []
    seen = 0
    for placement in placements:
        if placement.eligible != 1 or seen >= 2:
            continue
        ads = archive.ads_by_id([placement.ad_id])
        if not ads:
            continue
        for relative in ads[0].media_paths:
            path = archive.dataset_dir / relative
            if not path.exists():
                observations.append({"ad_id": placement.ad_id, "path": relative, "error": "missing file"})
                continue
            if path.suffix.lower() == ".mp4":
                observations.append(_video(settings, path, placement.ad_id, segments_by_ad.get(placement.ad_id), calls))
            else:
                observations.append(_image(settings, path, placement.ad_id, calls))
            seen += 1
            if seen >= 2:
                break
    return observations


def _image(settings: Settings, path: Path, ad_id: str, calls: list[dict] | None = None) -> dict:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    cached = _cache_path(settings, digest)
    if cached.exists():
        _record_cache(calls, "vision")
        return json.loads(cached.read_text(encoding="utf-8"))
    metadata: dict = {}
    text = complete_vision(
        settings,
        "Describe the visible product, people, and any readable words. One or two sentences.",
        path.read_bytes(),
        media_type="image/jpeg" if path.suffix.lower() in {".jpg", ".jpeg"} else "image/png",
        max_tokens=120,
        call_metadata=metadata,
    )
    _record_call(calls, "vision", metadata)
    record = {"ad_id": ad_id, "path": path.name, "sha256": digest, "modality": "image", "description": text.strip()}
    cached.write_text(json.dumps(record), encoding="utf-8")
    return record


def _video(
    settings: Settings,
    path: Path,
    ad_id: str,
    segment_seconds: float | None,
    calls: list[dict] | None = None,
) -> dict:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    timestamp = segment_seconds if segment_seconds is not None else _timestamp(settings, path)
    cached = _cache_path(settings, f"{digest}-{timestamp:.1f}")
    if cached.exists():
        _record_cache(calls, "vision")
        return json.loads(cached.read_text(encoding="utf-8"))
    frame = settings.cache_path / f"{digest}.jpg"
    subprocess.run(
        [settings.ffmpeg_path, "-y", "-ss", str(timestamp), "-i", str(path), "-frames:v", "1", str(frame)],
        check=False,
        capture_output=True,
    )
    if not frame.exists():
        return {"ad_id": ad_id, "path": path.name, "sha256": digest, "error": "frame extraction failed"}
    metadata: dict = {}
    text = complete_vision(
        settings,
        f"This frame is at {timestamp:.1f} seconds. Describe the visible action and any readable words.",
        frame.read_bytes(),
        media_type="image/jpeg",
        max_tokens=120,
        call_metadata=metadata,
    )
    _record_call(calls, "vision", metadata)
    record = {
        "ad_id": ad_id,
        "path": path.name,
        "sha256": digest,
        "modality": "video",
        "timestamp_seconds": round(timestamp, 1),
        "description": text.strip(),
    }
    cached.write_text(json.dumps(record), encoding="utf-8")
    return record


def _timestamp(settings: Settings, path: Path) -> float:
    completed = subprocess.run(
        [settings.ffprobe_path, "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        check=False,
        capture_output=True,
        text=True,
    )
    duration = 0.0
    if completed.returncode == 0 and completed.stdout:
        payload = json.loads(completed.stdout)
        duration = float(payload.get("format", {}).get("duration") or 0)
    return min(3.0, duration / 2 if duration else 0.0)


def _cache_path(settings: Settings, digest: str) -> Path:
    settings.cache_path.mkdir(parents=True, exist_ok=True)
    return settings.cache_path / f"{digest}.json"


def _record_call(calls: list[dict] | None, role: str, metadata: dict) -> None:
    if calls is None:
        return
    calls.append({"purpose": role, **metadata})


def _record_cache(calls: list[dict] | None, role: str) -> None:
    if calls is None:
        return
    calls.append(
        {
            "purpose": role,
            "call_id": str(uuid4()),
            "role": role,
            "status": "cache_hit",
            "cache_hit": True,
            "attempt": 0,
            "attempts": [],
            "prompt_tokens": None,
            "completion_tokens": None,
        }
    )
