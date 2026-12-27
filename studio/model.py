from __future__ import annotations

import re
import time
from typing import Any

import torch


class QwenRuntime:
    """Single resident Hugging Face model; specialist roles are prompt-driven calls."""

    def __init__(
        self,
        model_id: str = "Qwen/Qwen3.5-9B",
        cache_dir: str | None = None,
        load_in_4bit: bool = True,
    ):
        self.model_id = model_id
        self.cache_dir = cache_dir
        self.load_in_4bit = load_in_4bit
        self.processor = None
        self.model = None

    def load(self) -> "QwenRuntime":
        if not torch.cuda.is_available():
            raise RuntimeError(
                "A CUDA GPU is required for the current 9B/4-bit notebook setup. "
                "Enable a GPU accelerator in the notebook settings and rerun."
            )

        try:
            from transformers import AutoProcessor, AutoModelForMultimodalLM, BitsAndBytesConfig
        except ImportError as exc:
            raise RuntimeError(
                "Qwen3.5 requires a recent Transformers build. Run the notebook install cell first."
            ) from exc

        print(f"Loading {self.model_id} (4-bit={self.load_in_4bit}) ...")
        self.processor = AutoProcessor.from_pretrained(
            self.model_id,
            cache_dir=self.cache_dir,
            trust_remote_code=False,
        )

        load_kwargs: dict[str, Any] = {
            "device_map": "auto",
            "cache_dir": self.cache_dir,
            "torch_dtype": torch.float16,
            "low_cpu_mem_usage": True,
            "trust_remote_code": False,
        }
        if self.load_in_4bit:
            quantization = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_quant_type="nf4",
                bnb_4bit_compute_dtype=torch.float16,
                bnb_4bit_use_double_quant=True,
            )
            load_kwargs["quantization_config"] = quantization

        self.model = AutoModelForMultimodalLM.from_pretrained(
            self.model_id,
            **load_kwargs,
        )
        self.model.eval()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
            print(f"GPU allocated: {torch.cuda.memory_allocated() / 1024**3:.2f} GiB")
            print(f"GPU reserved:  {torch.cuda.memory_reserved() / 1024**3:.2f} GiB")
        print("Model loaded.")
        return self

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        profile: dict[str, Any] | None = None,
    ) -> str:
        if self.model is None or self.processor is None:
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

        # Qwen3.5 thinks by default. Keep thinking enabled for creative and
        # planning tasks; the generation cap prevents unbounded notebook runs.
        try:
            inputs = self.processor.apply_chat_template(
                messages,
                tokenize=True,
                add_generation_prompt=True,
                return_dict=True,
                return_tensors="pt",
                enable_thinking=True,
            )
        except TypeError:
            # Compatibility fallback: Qwen3.5's default template behavior is thinking mode.
            inputs = self.processor.apply_chat_template(
                messages,
                tokenize=True,
                add_generation_prompt=True,
                return_dict=True,
                return_tensors="pt",
            )

        inputs = inputs.to(self.model.device)
        input_length = inputs["input_ids"].shape[-1]
        generation_args = {
            "max_new_tokens": int(settings["max_new_tokens"]),
            "do_sample": True,
            "temperature": float(settings["temperature"]),
            "top_p": float(settings["top_p"]),
            "top_k": int(settings["top_k"]),
            "repetition_penalty": float(settings["repetition_penalty"]),
            "use_cache": True,
        }
        pad_token_id = getattr(self.processor.tokenizer, "pad_token_id", None)
        eos_token_id = getattr(self.processor.tokenizer, "eos_token_id", None)
        if pad_token_id is not None:
            generation_args["pad_token_id"] = pad_token_id
        if eos_token_id is not None:
            generation_args["eos_token_id"] = eos_token_id

        started = time.time()
        with torch.inference_mode():
            output_ids = self.model.generate(**inputs, **generation_args)
        elapsed = time.time() - started

        new_tokens = output_ids[0, input_length:]

        # Qwen emits its reasoning in a dedicated think block. Find the actual
        # special-token boundary before decoding with skip_special_tokens=True;
        # otherwise the delimiter itself disappears and internal reasoning may
        # be accidentally mixed into the structured stage output.
        tokenizer = self.processor.tokenizer
        think_end_id = tokenizer.convert_tokens_to_ids("</think>")
        if think_end_id is not None:
            positions = (new_tokens == think_end_id).nonzero(as_tuple=False)
            if positions.numel():
                new_tokens = new_tokens[int(positions[-1].item()) + 1:]

        text = self.processor.decode(new_tokens, skip_special_tokens=True).strip()
        print(f"Generated {len(new_tokens)} final-answer tokens in {elapsed:.1f}s.")
        return text
