from __future__ import annotations

import re
import time
from pathlib import Path
from typing import Any


DEFAULT_MODEL_REPO = "axteam/Qwen3.5-9B-GGUF"
DEFAULT_MODEL_FILE = "Qwen3.5-9B-Q4_K_M.gguf"


class QwenRuntime:
    """One resident Qwen3.5 GGUF model, accelerated by llama.cpp on Kaggle GPU."""

    def __init__(
        self,
        model_id: str = DEFAULT_MODEL_REPO,
        model_filename: str = DEFAULT_MODEL_FILE,
        cache_dir: str | None = None,
        model_path: str | None = None,
        n_ctx: int = 16384,
        n_gpu_layers: int = -1,
        n_threads: int = 4,
    ):
        self.model_id = model_id
        self.model_filename = model_filename
        self.cache_dir = Path(cache_dir or "model-cache").expanduser().resolve()
        self.model_path = Path(model_path).expanduser().resolve() if model_path else None
        self.n_ctx = int(n_ctx)
        self.n_gpu_layers = int(n_gpu_layers)
        self.n_threads = int(n_threads)
        self.model = None

    def _resolve_model_file(self) -> Path:
        if self.model_path and self.model_path.is_file():
            return self.model_path

        self.cache_dir.mkdir(parents=True, exist_ok=True)
        cached = self.cache_dir / self.model_filename
        if cached.is_file() and cached.stat().st_size > 1_000_000_000:
            return cached

        from huggingface_hub import hf_hub_download

        print(f"Downloading {self.model_id}/{self.model_filename} ...")
        downloaded = hf_hub_download(
            repo_id=self.model_id,
            filename=self.model_filename,
            local_dir=str(self.cache_dir),
        )
        resolved = Path(downloaded).resolve()
        if not resolved.is_file() or resolved.stat().st_size < 1_000_000_000:
            raise RuntimeError("The downloaded GGUF file is missing or unexpectedly small.")
        return resolved

    def load(self) -> "QwenRuntime":
        try:
            import torch
            import llama_cpp
            from llama_cpp import Llama
        except ImportError as exc:
            raise RuntimeError(
                "llama-cpp-python with the CUDA wheel and huggingface-hub must be installed first."
            ) from exc

        if not torch.cuda.is_available():
            raise RuntimeError(
                "Kaggle has not attached a CUDA GPU. In Notebook Settings, set Accelerator to GPU."
            )

        # Check the llama.cpp build itself before downloading the 5.78 GB model.
        # torch.cuda.is_available() only verifies PyTorch's CUDA runtime; it does
        # not prove that llama-cpp-python was compiled with a usable GPU backend.
        gpu_check = getattr(llama_cpp, "llama_supports_gpu_offload", None)
        if not callable(gpu_check):
            raise RuntimeError(
                "This llama-cpp-python build does not expose its GPU-offload check. "
                "Reinstall a supported CUDA wheel before downloading the model."
            )
        if not gpu_check():
            raise RuntimeError(
                "llama-cpp-python has no usable GPU backend. The installed binding is "
                "probably CPU-only or its CUDA libraries are unavailable. No model was "
                "downloaded. Reinstall the CUDA wheel and rerun this cell."
            )

        model_path = self._resolve_model_file()
        gpu_name = torch.cuda.get_device_name(0)
        gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
        print(f"Loading {self.model_id}")
        print(f"GGUF: {model_path} ({model_path.stat().st_size / 1024**3:.2f} GiB)")
        print(f"GPU: {gpu_name} ({gpu_memory:.1f} GiB)")
        print(f"Context: {self.n_ctx:,} tokens | GPU layers: all")

        # Q4_K_M fits on a single Kaggle P100/T4 GPU. If the notebook provides
        # two T4s, the second is not required for this 9B quantization.
        started = time.time()
        self.model = Llama(
            model_path=str(model_path),
            n_ctx=self.n_ctx,
            n_gpu_layers=self.n_gpu_layers,
            n_batch=512,
            n_threads=self.n_threads,
            use_mmap=True,
            use_mlock=False,
            flash_attn=False,
            verbose=True,
        )
        print(f"Model loaded in {time.time() - started:.1f}s.")
        print("The resident model is ready for all creative and production roles.")
        return self

    def smoke_test(self) -> str:
        """Run one tiny end-to-end chat check after loading the model."""
        if self.model is None:
            raise RuntimeError("Call load() before smoke_test().")

        response = self.model.create_chat_completion(
            messages=[
                {"role": "system", "content": "You are checking that chat inference works. Reply briefly."},
                {"role": "user", "content": "Reply with exactly the word READY."},
            ],
            temperature=0.1,
            top_p=0.9,
            top_k=20,
            max_tokens=128,
            stream=False,
        )
        message = response.get("choices", [{}])[0].get("message", {})
        output = (message.get("content") or "").strip()
        if "</think>" in output:
            output = output.rsplit("</think>", 1)[-1].strip()
        output = re.sub(r"^\\s*<think>[\\s\\S]*?</think>\\s*", "", output).strip()
        if not output:
            raise RuntimeError(
                "The model loaded but the chat smoke test returned no visible text. "
                "Check the GGUF chat template and llama.cpp compatibility."
            )
        print("Chat inference smoke test passed:", output[:160].replace("\\n", " "))
        return output

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        profile: dict[str, Any] | None = None,
    ) -> str:
        if self.model is None:
            raise RuntimeError("Call load() before generate().")

        settings = {
            "temperature": 1.0,
            "top_p": 0.95,
            "top_k": 20,
            "repetition_penalty": 1.0,
            "max_new_tokens": 4096,
        }
        if profile:
            settings.update(profile)

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        started = time.time()
        response = self.model.create_chat_completion(
            messages=messages,
            temperature=float(settings["temperature"]),
            top_p=float(settings["top_p"]),
            top_k=int(settings["top_k"]),
            repeat_penalty=float(settings["repetition_penalty"]),
            max_tokens=int(settings["max_new_tokens"]),
            stream=False,
        )
        elapsed = time.time() - started

        message = response["choices"][0]["message"]
        text = (message.get("content") or "").strip()
        if "</think>" in text:
            text = text.rsplit("</think>", 1)[-1].strip()
        text = re.sub(r"^\s*<think>[\s\S]*?</think>\s*", "", text).strip()

        usage = response.get("usage", {})
        completion_tokens = usage.get("completion_tokens")
        token_note = f"{completion_tokens} generated tokens" if completion_tokens is not None else "generation complete"
        print(f"{token_note} in {elapsed:.1f}s.")
        return text
