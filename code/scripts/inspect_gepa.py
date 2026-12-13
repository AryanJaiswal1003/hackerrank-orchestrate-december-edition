"""Inspect the installed standalone GEPA API without running optimization."""

from __future__ import annotations

import inspect
import json


def main() -> int:
    import gepa

    result = {
        "version": getattr(gepa, "__version__", "unknown"),
        "module": getattr(gepa, "__file__", None),
        "top_level": sorted(name for name in dir(gepa) if not name.startswith("_"))[:80],
    }
    for module_name in ("gepa.optimize_anything", "gepa.gepa_launcher"):
        try:
            module = __import__(module_name, fromlist=["*"])
            result[module_name] = {
                "functions": {
                    name: str(inspect.signature(value))
                    for name, value in vars(module).items()
                    if callable(value) and not name.startswith("_") and name in {"optimize_anything", "GEPAConfig", "EngineConfig", "ReflectionConfig", "TrackingConfig"}
                },
                "optimize_anything_doc": inspect.getdoc(getattr(module, "optimize_anything", None))[:4000]
                if hasattr(module, "optimize_anything")
                else None,
            }
        except Exception as exc:
            result[module_name] = {"error": type(exc).__name__}
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
