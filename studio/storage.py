from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4


def slugify(value: str, limit: int = 48) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value.lower()).strip("-")
    return (value[:limit].strip("-") or "episode")


class EpisodeProject:
    def __init__(self, output_root: str | Path, title: str):
        self.output_root = Path(output_root).expanduser().resolve()
        stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
        self.project_id = f"{stamp}-{slugify(title)}-{uuid4().hex[:6]}"
        self.root = self.output_root / self.project_id
        self.root.mkdir(parents=True, exist_ok=False)
        for folder in ("research", "concept", "story", "storyboard", "production", "assets", "audio", "renders", "export", "logs"):
            (self.root / folder).mkdir(parents=True, exist_ok=True)
        self.manifest: dict[str, Any] = {
            "project_id": self.project_id,
            "title": title,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "status": "in_progress",
            "completed_stages": [],
        }
        self.save_manifest()

    @classmethod
    def load(cls, project_root: str | Path) -> "EpisodeProject":
        """Reopen an existing episode folder without creating a new project."""
        root = Path(project_root).expanduser().resolve()
        manifest_path = root / "manifest.json"
        if not manifest_path.is_file():
            raise FileNotFoundError(f"Episode manifest not found: {manifest_path}")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if not isinstance(manifest, dict) or not manifest.get("project_id"):
            raise ValueError(f"Episode manifest is invalid: {manifest_path}")

        project = cls.__new__(cls)
        project.output_root = root.parent
        project.project_id = str(manifest["project_id"])
        project.root = root
        project.manifest = manifest
        for folder in ("research", "concept", "story", "storyboard", "production", "assets", "audio", "renders", "export", "logs"):
            (root / folder).mkdir(parents=True, exist_ok=True)
        return project

    def write_text(self, relative_path: str, content: str) -> Path:
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def write_json(self, relative_path: str, value: Any) -> Path:
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
        return path

    def complete_stage(self, stage: str) -> None:
        if stage not in self.manifest["completed_stages"]:
            self.manifest["completed_stages"].append(stage)
        self.manifest["last_completed_stage"] = stage
        self.save_manifest()

    def save_manifest(self) -> None:
        path = self.root / "manifest.json"
        path.write_text(json.dumps(self.manifest, ensure_ascii=False, indent=2), encoding="utf-8")
