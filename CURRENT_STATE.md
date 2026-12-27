# Current State and Session Handoff

**Last updated:** 2026-12-27  
**Phase:** First live Kaggle GPU run — accelerator enabled; runtime checks pending  
**Implementation:** End-to-end creative-to-draft pipeline committed; operator has enabled Kaggle GPU, but live runtime execution is still unverified  
**Channel brand:** Undecided  
**Creative authority:** Human operator only

## Live session log

The operator reports that the Kaggle notebook now has its GPU accelerator enabled. This is a confirmed user report about the notebook UI, not yet a runtime-level GPU check. Continue from the exact cell sequence, expected outputs, failure safeguards, and live checklist in [docs/11-kaggle-first-run-log.md](docs/11-kaggle-first-run-log.md). Do not restart the setup or claim GPU inference until the corresponding notebook cells actually succeed.

## Project summary

Build a one-person, AI-operated studio that creates original fictional absurdist animated explainer-style stories for a global English-speaking short-form audience. Stories are deliberately made up and built around strange premises, escalating causal chains, confident narration, and entertaining payoffs. A self-hosted open-weight model handles research support, ideas, writing, storyboarding, and production planning. Python, original SVG assets, a deterministic vector renderer, local TTS, and FFmpeg handle the production work. The business objective is audience growth and eventual revenue, not personal expression or a channel tied to the operator's interests.

## Confirmed decisions

| Area | Decision |
|---|---|
| Content | Completely fictional, absurd mini-stories in an explainer/storytelling format |
| Audience | Global, primarily English-speaking |
| Presentation | Faceless |
| Main format | Animated short-form videos |
| Business objective | Growth first; eventual monetization |
| Visual media | No AI-generated images or video; use model-authored SVG/code, original assets, and conventional animation |
| AI work | Research support, ideation, writing, story revision, storyboarding, vector asset source, narration, and production planning |
| Model | Qwen3.5-9B, Q4_K_M GGUF quantization |
| Model repository | axteam/Qwen3.5-9B-GGUF |
| Backend | llama.cpp through llama-cpp-python CUDA wheel |
| Hosting | Kaggle Notebooks GPU |
| Model context | 16,384 tokens initially; Qwen's much larger theoretical context is deliberately not allocated on a free GPU |
| GPU allocation | All model layers on one P100 or T4 GPU; a second T4 is not required for this 9B Q4 file |
| Persistence | Kaggle notebook output under /kaggle/working/studio_workspace; attach latest notebook output in later sessions |
| Canonical source | GitHub repository |
| Finished-video judgement | Exclusively the operator's decision; no AI scoring, approval, rejection, or publishability judgement |
| Diagnostics | Objective technical faults only; no subjective creative evaluation |

## Media interpretation

The visual pipeline uses no text-to-image or text-to-video generation. The model writes original SVG vector source and scene instructions; deterministic code renders and animates them.

Local synthetic narration is implemented with Kokoro-82M because automated narration was requested. If the operator intends “no AI-generated media” to prohibit synthetic audio as well as generated images/video, disable Kokoro and substitute recorded narration.

## Implemented components

- AGENTS.md: model-facing entry point and precedence rules.
- studio/knowledge.py: loads the Markdown knowledge library locally and injects the Constitution, current project state, Creative Bible, relevant stage bibles, and role prompts.
- studio/model.py: loads Qwen3.5-9B Q4_K_M GGUF through llama.cpp, verifies the llama.cpp GPU backend before downloading weights, offloads all model layers to one GPU, and exposes a small chat-inference smoke test.
- studio/research.py: lightweight DDGS search adapter.
- studio/pipeline.py: research brief → ideas → story architecture → scriptwriting → written-story revision → storyboard → production plan → SVG assets.
- studio/storage.py: episode folders, stage artifacts, manifests, and reopening existing projects.
- studio/pipeline.py: validates and reuses completed creative-stage checkpoints; `studio.resume_episode(path)` continues from the first missing or invalid stage.
- Media continuation: narration is reused only when the voice and script hash match; vector video is reused only when the source fingerprint and output settings match. `force=True` rebuilds media.
- studio/audio.py: local Kokoro narration, generated on CPU.
- studio/renderer.py: deterministic Python/Pillow/CairoSVG vector animation.
- studio/assemble.py: FFmpeg audio/video assembly and objective technical diagnostics.
- notebooks/Studio_Kaggle.ipynb: Kaggle GPU setup, previous-workspace restoration, repository clone, model loading, idea generation, episode production, rendering, narration, and final MP4 display.
- requirements-kaggle.txt: Kaggle's non-model Python dependencies.

## Model and storage details

The current runtime uses axteam/Qwen3.5-9B-GGUF/Qwen3.5-9B-Q4_K_M.gguf, approximately 5.8 GB. The base model card is https://huggingface.co/Qwen/Qwen3.5-9B; the quantized GGUF repository is https://huggingface.co/axteam/Qwen3.5-9B-GGUF.

The runtime uses llama.cpp's embedded GGUF chat template rather than loading the multimodal Transformers processor/vision tower. It sets n_gpu_layers=-1, n_ctx=16384, n_batch=512, and keeps the resident model on one GPU. The rest of the production path is CPU-based to conserve accelerator memory.

The Kaggle workspace is /kaggle/working/studio_workspace:
- model-cache/ holds the downloaded GGUF.
- projects/ holds idea batches and episode folders.
- projects/episodes/<id>/ holds scripts, storyboard, SVGs, audio, renders, export, logs, and manifests.

Kaggle's current documentation describes up to 20 GB of notebook output under /kaggle/working, which can be attached as an input to a future notebook. After a production run, save a notebook version and attach the latest output through Input → Add Input → Notebooks next time. The notebook restores the model cache and project files into the writable workspace. Keep the combined workspace below the output limit.

## Current runtime research snapshot — 2026-12-27

- Kaggle Notebook docs: P100 and T4 x2 GPU options; 12-hour execution sessions; up to 20 GB saved /kaggle/working output: https://www.kaggle.com/docs/notebooks
- Kaggle GPU guide: weekly GPU use quota around 30 hours, sometimes higher depending on demand: https://www.kaggle.com/docs/efficient-gpu-usage
- Qwen3.5-9B model card and architecture docs: https://huggingface.co/Qwen/Qwen3.5-9B and https://huggingface.co/docs/transformers/model_doc/qwen3_5
- Q4_K_M GGUF quantization (5.8 GB): https://huggingface.co/axteam/Qwen3.5-9B-GGUF
- llama.cpp Python CUDA wheels and install instructions: https://github.com/abetlen/llama-cpp-python
- Kokoro TTS model card: https://huggingface.co/hexgrad/Kokoro-82M
- DDGS metasearch package: https://github.com/deedy5/ddgs
- Blender Python API: https://docs.blender.org/api/current/
- FFmpeg: https://github.com/FFmpeg/FFmpeg

Free GPU access and weekly quotas remain subject to Kaggle availability. These are dated snapshots, not guarantees.

## What is not yet verified

**Automated source checks:** Python compilation and unit tests passed on Python 3.10, 3.11, and 3.12 in [GitHub Actions run 28](https://github.com/Abela111234/preaching/actions/runs/52109203319). This covers the runtime helpers, saved-stage recovery, render fingerprinting, and Kaggle notebook syntax/preflight assertions. It does not test CUDA inference, TTS, or video rendering on Kaggle hardware.

- The operator reports that the Kaggle GPU accelerator is enabled. Actual GPU visibility still needs confirmation from notebook code cell 4 (`torch.cuda.is_available()` and device name).
- No successful model load has been confirmed on the operator's Kaggle account; the new llama.cpp GPU-offload check and post-load chat smoke test still need a live Kaggle run.
- The llama-cpp-python CUDA wheel has not been installed in the live Kaggle environment. The notebook now stops on a failed prebuilt wheel by default; compiling llama.cpp from source requires an explicit `ALLOW_SOURCE_BUILD = True` change.
- The current GGUF's embedded chat template has not yet been exercised in the notebook.
- DDGS live search has not yet been exercised inside Kaggle.
- Kokoro pronunciation/voice has not yet been listened to by the operator.
- SVG rendering, audio generation, and final FFmpeg assembly have not yet completed in a live notebook run.
- No first pilot video has been produced.
- No channel name or logo has been finalized.

## Next actions

Follow [docs/11-kaggle-first-run-log.md](docs/11-kaggle-first-run-log.md). Code cell 2 is complete. The operator's next action is notebook code cell **4** (Install the runtime), followed by **6 → 8**, individually and in order, then stop before cell 10. Cell 4 confirms the live GPU and installs dependencies; cell 6 loads Qwen3.5-9B and runs the inference smoke test; cell 8 generates six ideas. The operator chooses the premise before cell 10 is run. After production, run cell 12 and save the Kaggle workspace output. Update the live-run checklist only after real output is reported.

## New-session handoff

Start at README.md, then read this file and [docs/11-kaggle-first-run-log.md](docs/11-kaggle-first-run-log.md), followed by AGENTS.md, the Studio Constitution, relevant bibles, architecture, prompts, schemas, and ROADMAP.md. Inspect the live-run checklist and resume from its first unchecked item; do not repeat completed setup or assume unreported cells succeeded. Verify actual code and GPU behavior before claiming successful inference or rendering. The operator alone decides the quality and publication status of a completed video.
