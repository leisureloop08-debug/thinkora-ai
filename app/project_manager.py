"""Versioned local project persistence."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

PROJECT_VERSION = 1

class ProjectManager:
    """Save and load portable Thinkora project JSON files."""
    def save(self, project: dict[str, Any], path: Path) -> Path:
        path = path.expanduser().resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"thinkora_version": PROJECT_VERSION, **project}
        path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        return path

    def load(self, path: Path) -> dict[str, Any]:
        payload = json.loads(path.expanduser().read_text(encoding="utf-8"))
        version = payload.get("thinkora_version", 1)
        if version > PROJECT_VERSION:
            raise ValueError(f"Project version {version} is newer than this app supports.")
        payload.pop("thinkora_version", None)
        return payload
