"""Check the local archive, tools, and one real model call. Credential values are never printed."""

from __future__ import annotations

import importlib
import shutil
import subprocess
import sys
from pathlib import Path

from pydantic import BaseModel

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "code"))

from config import RESERVED_NAMES, load_settings  # noqa: E402
from providers.llm import InferenceError, complete_structured, complete_text, redact  # noqa: E402
from providers.vision import complete_vision  # noqa: E402


class Probe(BaseModel):
    ok: bool


def main() -> int:
    settings = load_settings()
    failed = False
    print("imports")
    for name in ("pydantic", "litellm", "langgraph", "PIL", "scipy", "dotenv"):
        module = importlib.import_module(name)
        version = getattr(module, "__version__", None) or getattr(module, "VERSION", "imported")
        print(f"  {name} {version}")
    print(f"dataset {'present' if (settings.dataset_path / 'marketing_requests.csv').exists() else 'MISSING'}")
    print("credentials")
    for name, present in settings.credential_flags().items():
        print(f"  {name} {'present' if present else 'absent'}")
    print(f"llm {settings.llm_provider}/{settings.llm_model}")
    print(f"vision {settings.vision_provider}/{settings.vision_model}")
    print(f"eval {settings.eval_provider}/{settings.eval_model}")
    print(
        "limits "
        f"tools={settings.max_tool_calls} repairs={settings.max_repair_attempts} "
        f"retries={settings.max_request_retries} timeout={settings.request_timeout_seconds} "
        f"temperature={settings.model_temperature}"
    )
    print("reserved")
    for name in RESERVED_NAMES:
        state = "NOT_IMPLEMENTED"
        print(f"  {name}={settings.reserved.get(name, '')} {state}")
    for path in (settings.trace_path, settings.cache_path):
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        print(f"writable {path}")
    failed |= not _tool(settings.ffmpeg_path, ["-version"])
    failed |= not _tool(settings.ffprobe_path, ["-version"])
    failed |= not _local_media(settings.dataset_path)
    if not settings.has_secret(settings.provider_secret_name(settings.llm_provider)):
        print("inference BLOCKED credential absent")
        failed = True
    else:
        failed |= not _inference(settings)
    if settings.gepa_enabled:
        print("gepa NOT_IMPLEMENTED")
        failed = True
    print("doctor FAIL" if failed else "doctor PASS")
    return 1 if failed else 0


def _tool(binary: str, args: list[str]) -> bool:
    resolved = shutil.which(binary) or binary
    try:
        completed = subprocess.run([resolved, *args], check=False, capture_output=True, text=True)
    except OSError as exc:
        print(f"  {binary} MISSING {exc.__class__.__name__}")
        return False
    line = (completed.stdout or completed.stderr).splitlines()
    print(f"  {binary} {line[0] if line else 'no output'} exit={completed.returncode}")
    return completed.returncode == 0


def _local_media(dataset: Path) -> bool:
    from PIL import Image

    images = sorted((dataset / "media").rglob("*.jpg"))
    videos = sorted((dataset / "media").rglob("*.mp4"))
    if not images or not videos:
        print("local media MISSING")
        return False
    with Image.open(images[0]) as image:
        image.load()
        print(f"pillow {images[0].name} {image.size}")
    settings = load_settings()
    ffprobe = shutil.which(settings.ffprobe_path) or settings.ffprobe_path
    completed = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "json", str(videos[0])],
        check=False,
        capture_output=True,
        text=True,
    )
    print(f"ffprobe {videos[0].name} exit={completed.returncode}")
    return completed.returncode == 0


def _inference(settings) -> bool:
    try:
        text = complete_text(settings, "Reply with the single word pong.", max_tokens=8)
        print(f"text_inference {text.strip()[:40]!r}")
        parsed = complete_structured(
            settings,
            'Return JSON {"ok": true}.',
            Probe,
            max_tokens=16,
        )
        print(f"structured_output ok={parsed.ok}")
        from PIL import Image
        import io

        buffer = io.BytesIO()
        Image.new("RGB", (8, 8), (220, 20, 20)).save(buffer, format="PNG")
        seen = complete_vision(settings, "Name the dominant color in one word.", buffer.getvalue(), max_tokens=8)
        print(f"vision_inference {seen.strip()[:40]!r}")
    except (InferenceError, Exception) as exc:
        print(f"inference FAILED {redact(str(exc))[:300]}")
        return False
    return True


if __name__ == "__main__":
    sys.exit(main())
