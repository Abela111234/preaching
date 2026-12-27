# Model and Runtime Research

**Research snapshot:** 2026-12-27  
**Primary runtime:** Kaggle Notebooks  
**Primary model:** Qwen3.5-9B Q4_K_M GGUF  
**Status:** Configured in code; live Kaggle GPU execution remains unverified.

## 1. Main model requirements

The LLM handles original premise generation, causal storytelling, scriptwriting, written-story revision, structured storyboards, vector asset source, and animation/production instructions.

Use one resident model with different prompts and generation profiles for specialist roles.

## 2. Base model

**Qwen/Qwen3.5-9B**

Official Hugging Face model card: https://huggingface.co/Qwen/Qwen3.5-9B

The model card lists Apache-2.0 licensing and 9B parameters. The model is natively multimodal, but this studio uses its text generation capability only. We do not load its vision tower because the studio does not use generated or interpreted images in its creative pipeline.

Official Qwen3.5 architecture documentation: https://huggingface.co/docs/transformers/model_doc/qwen3_5

## 3. Quantized model file

**Repository:** https://huggingface.co/axteam/Qwen3.5-9B-GGUF  
**File:** Qwen3.5-9B-Q4_K_M.gguf  
**Approximate size:** 5.8 GB  
**Format:** GGUF, Q4_K_M, for llama.cpp.

The quantized repository identifies the original Qwen3.5-9B checkpoint and provides a 5.8 GB Q4_K_M file with the original chat template embedded in GGUF metadata.

This is a post-training quantization, not a fine-tuned model. Q4_K_M is the starting compromise between model capacity, creative performance, download size, and free notebook GPU memory.

## 4. Inference backend: llama.cpp

Use llama-cpp-python with a CUDA-enabled wheel. Official install and wheel information:
https://github.com/abetlen/llama-cpp-python

The current wheel documentation lists CUDA 12 wheels supporting NVIDIA compute capability 6.0 and newer. This covers the Kaggle P100 and T4 GPU options listed in Kaggle's notebook documentation.

The notebook installs from the CUDA 12.5 wheel index:
https://abetlen.github.io/llama-cpp-python/whl/cu125

The notebook checks that the Kaggle Python runtime is 3.10–3.12 and that the selected GPU has compute capability 6.0 or newer before installation. It attempts the prebuilt wheel first and stops on failure by default; source compilation is available only after deliberately setting `ALLOW_SOURCE_BUILD = True`. The model loader independently calls `llama_supports_gpu_offload()` before downloading the GGUF, so a CPU-only llama.cpp build cannot trigger the 5.78 GB model download.

Runtime settings:
- n_gpu_layers=-1: offload all model layers to one GPU.
- n_ctx=16384: generous working context while keeping KV-cache memory under control.
- n_batch=512.
- n_threads=4.
- flash_attn=False for a conservative compatibility baseline.

The GGUF metadata supplies the Qwen chat template; llama.cpp can select the embedded tokenizer chat template automatically. The model's default thinking behavior remains enabled. The system strips the final <think>...</think> block from the returned answer before it reaches downstream stages.

The 9B Q4 file fits on one 16 GB P100 or T4. A second T4 is not required for the initial implementation.

## 5. Why GGUF instead of Transformers + bitsandbytes

The previous Colab prototype planned to download the full Transformers checkpoint and quantize it during model loading. That adds unnecessary download, cache, and setup overhead for this text-only use case.

The GGUF path:
- Downloads a ~5.8 GB quantized file instead of the full-precision checkpoint.
- Uses llama.cpp CUDA offload directly.
- Avoids loading the multimodal vision tower.
- Avoids Transformers and bitsandbytes runtime dependencies.
- Keeps the model in one resident instance across all production roles.

This is the primary architecture now. Do not silently switch back to the old Transformers loader.

## 6. Kaggle compute

Official documentation:
- Notebook resource and output documentation: https://www.kaggle.com/docs/notebooks
- Efficient GPU usage: https://www.kaggle.com/docs/efficient-gpu-usage

The current Kaggle documentation describes:
- P100 or T4 x2 GPU options.
- 12-hour execution sessions for CPU/GPU notebooks.
- Up to 20 GB of saved notebook output in /kaggle/working.
- A weekly GPU quota around 30 hours, sometimes higher depending on demand.
- Free GPU availability may be queued or limited.

The studio uses one GPU. Animation rendering and TTS run on CPU to avoid competing with the resident LLM.

## 7. Persistent workspace

The notebook keeps:
- Model weights in /kaggle/working/studio_workspace/model-cache.
- Idea batches and episode projects in /kaggle/working/studio_workspace/projects.

Kaggle notebook output can be attached to future notebooks as an input. After a production run, save a notebook version. In the next session, attach the latest saved notebook output through Input → Add Input → Notebooks. The first notebook cell restores the previous workspace into the writable /kaggle/working directory.

Keep the total output below Kaggle's 20 GB output limit. Do not attach large unrelated datasets.

## 8. Research and current information

The local model does not browse by itself. The pipeline uses a lightweight DDGS search adapter to retrieve current search-result titles, URLs, and snippets, then asks the local research role to synthesize a compact source-backed brief.

DDGS project: https://github.com/deedy5/ddgs

The current first pass does not fetch full source pages. Improve with direct source-page reading only where snippets do not substantiate an important factual detail.

## 9. Narration candidate

Kokoro-82M model card: https://huggingface.co/hexgrad/Kokoro-82M

This is the initial local English TTS candidate. It runs on CPU to leave GPU memory available for the LLM. Check the model card's license/voice terms before use and let the operator listen to the first rendered voice.

## 10. Animation and assembly

- SVG/Pillow/CairoSVG: original vector assets and deterministic layer animation.
- Blender: optional for shots that genuinely benefit from 3D; not required for every episode.
- FFmpeg: video assembly, audio muxing, subtitles, encoding, and file diagnostics.

References:
- https://docs.blender.org/api/current/
- https://github.com/FFmpeg/FFmpeg
- https://cairosvg.org/documentation/

## 11. Model selection rule

Qwen3.5-9B Q4_K_M is the chosen starting model, not a permanent winner. First run the production pipeline on the real Kaggle GPU. Optimize based on actual speed, memory, story output, structured output, and production throughput rather than testing every model release.
