# Model and Runtime Research

**Research snapshot:** 2026-12-27  
**Status:** Candidates only; no candidate has been benchmarked on the operator's actual account.

This page must be refreshed before implementation decisions. Model names, free GPU quotas, and package compatibility change.

## 1. Main model requirements

The LLM must generate unusual original premises, maintain causal chains, write natural spoken English, create non-obvious endings, follow constraints, produce reliable JSON/storyboards, and assist with Python/Blender/FFmpeg code.

Do not select solely from general benchmark rankings. Use the studio's own test prompts.

## 2. First candidates

### Qwen3.5-9B

Model card: https://huggingface.co/Qwen/Qwen3.5-9B

The current Hugging Face model card lists Apache-2.0 licensing, 9B language-model parameters, native 262,144-token context, and compatibility with Transformers, vLLM, SGLang, and KTransformers.

Why test it: a plausible quantized starting point for a constrained notebook environment, with enough capacity to test as the central writer/planner.

Caveats: long advertised context does not mean a free GPU can run at that context length. Weight memory is not the entire memory requirement; KV cache, activations, CUDA, and runtime overhead also matter. Test the exact quantization and library versions.

### Qwen3.6-27B

Model card: https://huggingface.co/Qwen/Qwen3.6-27B

A larger candidate for later tests on higher-memory hardware. It is not the first target for a typical free notebook GPU. Test only after the 9B workflow is stable or when a suitable accelerator is available.

### Other candidates

Keep a rolling shortlist of current open-weight instruct models. Check official model card, license, architecture, parameter count, quantized checkpoint provenance, hardware memory needs, custom-code requirements, structured-output/tool support, and relevant benchmark evidence.

Trending rank is not a quality guarantee.

## 3. Private model benchmark

Create at least 20 repeatable prompts covering:
- Absurd business premise.
- Escalating bureaucracy story.
- Material/industry-inspired fictional story.
- Unexpected ending.
- Strict duration/word budget.
- Distinctness from supplied previous episode.
- JSON storyboard.
- Asset manifest.
- Blender Python helper.
- FFmpeg command generation.

Run identical prompts with identical constraints and record raw outputs, model revisions, decoding settings, latency, token speed, JSON validity, and actual human preference among the candidate outputs if the operator chooses to compare them.

This benchmark selects a useful production model. It is not an automated evaluation of finished videos.

## 4. Quantization and loading

Start with a practical quantization that fits the actual available VRAM. Compare inference backends only after checking architecture compatibility.

Do not assume bitsandbytes, GPTQ, AWQ, GGUF, or a specific attention backend supports every checkpoint equally. Pin compatible packages after a working test.

Load one main model at a time. Use role-specific prompts with a shared model to conserve memory.

## 5. Free compute

### Kaggle Notebooks

Official GPU guide: https://www.kaggle.com/docs/efficient-gpu-usage  
Notebook docs: https://www.kaggle.com/docs/notebooks

Kaggle's official GPU guide describes a weekly GPU quota around 30 hours, sometimes higher depending on demand. Notebook docs describe session limits and hardware/availability constraints.

Use Kaggle for batch jobs, not always-on hosting. Check the accelerator assigned to each session. Persist checkpoints and media outside ephemeral runtime storage.

### Google Colab

Official FAQ: https://research.google.com/colaboratory/faq.html

Colab says free resources are not guaranteed; quotas, GPU types, runtime availability, and idle limits fluctuate. It remains useful for quick tests and Drive integration but is not a fixed-spec permanent host.

### Platform comparison

Do not declare a permanent winner from advertised quotas. Benchmark:
- GPU actually assigned.
- Model load success.
- Free VRAM after load.
- Tokens per second.
- Time to create a complete story package.
- TTS speed if enabled.
- Blender render performance if GPU rendering is attempted.
- Session interruption behavior.
- Checkpoint recovery.
- Time to save outputs persistently.

Measure complete production throughput, not only LLM tokens per second.

## 6. Live search adapter\n\nThe first research implementation uses the open-source `ddgs` Python package as a keyless metasearch adapter. It can aggregate text-search results from several search backends and returns titles, URLs, and snippets. Official project documentation: https://github.com/deedy5/ddgs and https://pypi.org/project/ddgs/.\n\nThis is a lightweight first pass, not a guarantee of uninterrupted access or complete source extraction. Search engines may rate-limit or block requests, result order varies, and snippets are not enough to substantiate every claim. The system saves raw search results, asks the local research role to extract only supported claims with exact URLs, and records uncertainties. Add direct page extraction for important facts when needed.\n\n## 7. Narration candidate: Kokoro-82M

Model card: https://huggingface.co/hexgrad/Kokoro-82M

The current card lists Apache-2.0 and English TTS. It is a lightweight first candidate. Test naturalness, pronunciation, prosody, expressive range, and reproducibility with the real scripts. If synthetic audio is not permitted, do not use it.

## 8. Animation and assembly

**Blender:** Current Python API documentation is at https://docs.blender.org/api/current/. Use it for scenes that benefit from 3D staging, rigs, lighting, cameras, or procedural environments. Confirm installed version and API compatibility before generating scripts.

**FFmpeg:** Official project at https://github.com/FFmpeg/FFmpeg. Use for probing, audio mixing, subtitles, compositing, encoding, and final assembly. Pin the installed version and review release/security updates.

**Python:** Pin dependencies after an end-to-end test. Upgrade deliberately rather than during an active production run.

## 9. Model selection rule

No model is permanently selected by reputation. Choose after controlled tests on the actual runtime. Consider story output, structured-output reliability, code assistance, license, memory use, speed, and repeatability. Keep the model adapter replaceable.
