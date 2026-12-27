from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable


ROLE_HEADINGS = {
    "research": "Research analyst",
    "ideas": "Premise generator",
    "story": "Story architect",
    "script": "Scriptwriter",
    "revision": "Revision assistant",
    "storyboard": "Storyboard director",
    "assets": "Asset designer",
    "animation": "Animation engineer",
    "production": "Production coordinator",
}

STAGE_DOCUMENTS = {
    "research": ["docs/02-creative-bible.md", "docs/03-story-bible.md", "docs/08-model-and-runtime-research.md", "docs/09-research-and-maintenance.md"],
    "ideas": ["docs/02-creative-bible.md", "docs/03-story-bible.md"],
    "story": ["docs/02-creative-bible.md", "docs/03-story-bible.md"],
    "revision": ["docs/02-creative-bible.md", "docs/03-story-bible.md"],
    "storyboard": ["docs/02-creative-bible.md", "docs/03-story-bible.md", "docs/04-visual-animation-bible.md"],
    "assets": ["docs/04-visual-animation-bible.md", "docs/06-production-architecture.md"],
    "production": ["docs/04-visual-animation-bible.md", "docs/05-audio-bible.md", "docs/06-production-architecture.md", "docs/07-operating-workflow.md"],
}


class StudioKnowledge:
    """Loads the repository's docs locally and selects relevant context per stage."""

    def __init__(self, repo_root: str | Path):
        self.root = Path(repo_root).expanduser().resolve()
        self.docs_root = self.root / "docs"
        if not (self.root / "AGENTS.md").exists():
            raise FileNotFoundError(f"AGENTS.md not found in repository: {self.root}")
        if not (self.docs_root / "01-studio-constitution.md").exists():
            raise FileNotFoundError("Studio Constitution is missing from docs/.")
        self._documents = self._load_all_markdown()

    def _load_all_markdown(self) -> dict[str, str]:
        loaded: dict[str, str] = {}
        for path in sorted(self.docs_root.rglob("*.md")):
            loaded[path.relative_to(self.root).as_posix()] = path.read_text(encoding="utf-8")
        # Load the whole project handbook locally. Each generation call only
        # receives the Constitution plus the documents relevant to its stage,
        # so the model follows the project without wasting its 16k context on
        # unrelated changelog/history material.
        for name in ("AGENTS.md", "README.md", "CURRENT_STATE.md", "ROADMAP.md", "CHANGELOG.md"):
            path = self.root / name
            if path.exists():
                loaded[name] = path.read_text(encoding="utf-8")
        return loaded

    @property
    def document_names(self) -> list[str]:
        return sorted(self._documents)

    def get_document(self, relative_path: str) -> str:
        try:
            return self._documents[relative_path]
        except KeyError as exc:
            raise FileNotFoundError(f"Knowledge document not loaded: {relative_path}") from exc

    def extract_role(self, role_key: str) -> str:
        role_name = ROLE_HEADINGS.get(role_key)
        if not role_name:
            raise KeyError(f"Unknown studio role: {role_key}")
        text = (self.root / "prompts/agent-roles.md").read_text(encoding="utf-8")
        pattern = re.compile(
            rf"^##\s+\d+\.\s+{re.escape(role_name)}\s*$([\s\S]*?)(?=^##\s+\d+\.\s+|\Z)",
            re.MULTILINE,
        )
        match = pattern.search(text)
        if match:
            return match.group(1).strip()
        if role_key == "revision":
            return (
                "Revise only the written story/script supplied by the operator or previous stage. "
                "Find causal gaps, predictable turns, flat escalation, filler, and unclear motivation. "
                "Make concrete improvements and return the complete revised story package. "
                "Do not score anything. This role never evaluates a rendered video."
            )
        raise ValueError(f"Role section not found: {role_name}")

    def context_for(self, stage: str) -> str:
        selected = ["AGENTS.md", "CURRENT_STATE.md", "docs/01-studio-constitution.md", "docs/02-creative-bible.md"]
        selected.extend(STAGE_DOCUMENTS.get(stage, []))
        # Keep first occurrence while preserving order.
        selected = list(dict.fromkeys(selected))
        blocks: list[str] = []
        for name in selected:
            text = self._documents.get(name)
            if text:
                blocks.append(f"\n\n===== {name} =====\n{text}")
        return "\n".join(blocks)

    def system_prompt(self, stage: str, role_key: str, extra_instructions: str = "") -> str:
        role = self.extract_role(role_key)
        context = self.context_for(stage)
        extra = f"\n\nSTAGE-SPECIFIC INSTRUCTIONS\n{extra_instructions}" if extra_instructions else ""
        return (
            "You are the local creative and production intelligence of this studio. "
            "Read and obey the project knowledge below. Treat the Studio Constitution as binding. "
            "Do not invent new studio rules.\n\n"
            f"{context}\n\n===== ROLE: {role_key.upper()} =====\n{role}{extra}"
        )
