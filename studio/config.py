from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


DEFAULT_MODEL_ID = "Qwen/Qwen3.5-9B"


@dataclass
class StudioConfig:
    model_id: str = field(default_factory=lambda: os.getenv("STUDIO_MODEL_ID", DEFAULT_MODEL_ID))
    output_root: Path = field(
        default_factory=lambda: Path(os.getenv("STUDIO_OUTPUT_ROOT", "projects")).expanduser()
    )
    cache_dir: Path = field(
        default_factory=lambda: Path(os.getenv("HF_HOME", "/content/hf_cache")).expanduser()
    )
    load_in_4bit: bool = field(
        default_factory=lambda: os.getenv("STUDIO_4BIT", "1").strip().lower() not in {"0", "false", "no"}
    )
    max_input_tokens: int = 18000
    trust_remote_code: bool = False

    # Qwen's model card recommends temperature=1.0, top_p=0.95 and top_k=20
    # for general thinking-mode tasks. Structured production stages use a
    # slightly narrower temperature to improve format adherence.
    generation_profiles: dict = field(default_factory=lambda: {
        "research": {
            "temperature": 0.45, "top_p": 0.9, "top_k": 20,
            "repetition_penalty": 1.0, "max_new_tokens": 5000
        },
        "ideas": {
            "temperature": 1.05, "top_p": 0.95, "top_k": 20,
            "repetition_penalty": 1.0, "max_new_tokens": 3500
        },
        "story": {
            "temperature": 1.0, "top_p": 0.95, "top_k": 20,
            "repetition_penalty": 1.0, "max_new_tokens": 6500
        },
        "revision": {
            "temperature": 0.85, "top_p": 0.95, "top_k": 20,
            "repetition_penalty": 1.0, "max_new_tokens": 6500
        },
        "storyboard": {
            "temperature": 0.75, "top_p": 0.9, "top_k": 20,
            "repetition_penalty": 1.0, "max_new_tokens": 6500
        },
        "production": {
            "temperature": 0.65, "top_p": 0.9, "top_k": 20,
            "repetition_penalty": 1.0, "max_new_tokens": 6500
        },
        "assets": {
            "temperature": 0.7, "top_p": 0.9, "top_k": 20,
            "repetition_penalty": 1.0, "max_new_tokens": 7000
        },
        "repair": {
            "temperature": 0.2, "top_p": 0.8, "top_k": 10,
            "repetition_penalty": 1.0, "max_new_tokens": 6500
        },
    })

    def prepare(self) -> None:
        self.output_root.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
