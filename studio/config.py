from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


DEFAULT_MODEL_ID = "axteam/Qwen3.5-9B-GGUF"
DEFAULT_MODEL_FILE = "Qwen3.5-9B-Q4_K_M.gguf"


@dataclass
class StudioConfig:
    model_id: str = field(default_factory=lambda: os.getenv("STUDIO_MODEL_ID", DEFAULT_MODEL_ID))
    model_filename: str = field(default_factory=lambda: os.getenv("STUDIO_MODEL_FILE", DEFAULT_MODEL_FILE))
    model_backend: str = "llama.cpp"
    output_root: Path = field(
        default_factory=lambda: Path(os.getenv("STUDIO_OUTPUT_ROOT", "projects")).expanduser()
    )
    cache_dir: Path = field(
        default_factory=lambda: Path(os.getenv("STUDIO_MODEL_CACHE", "model-cache")).expanduser()
    )
    n_ctx: int = 16384
    n_gpu_layers: int = -1
    n_threads: int = 4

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
