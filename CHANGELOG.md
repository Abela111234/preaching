# Changelog

## 2026-12-27 — Kaggle workspace setup confirmed
- Operator successfully ran notebook code cell 2: a fresh persistent workspace was created at `/kaggle/working/studio_workspace`, and the repository cloned to `/kaggle/working/studio-source`.
- No previous workspace was attached and no episode folders existed; recorded as the expected fresh first-run state, not an error.
- Next action is code cell 4 to verify live GPU visibility and install runtime dependencies.

## 2026-12-27 — First live Kaggle GPU run initiated
- Recorded the operator's confirmation that the Kaggle notebook GPU accelerator is now enabled; actual device visibility is still pending code-cell verification.
- Added docs/11-kaggle-first-run-log.md with the exact code-cell sequence (2 → 4 → 6 → 8), stopping point before episode production, expected outputs, failure safeguards, checklist, and new-chat handoff.
- Updated README.md and CURRENT_STATE.md to resume from the live-run log instead of repeating Kaggle setup or assuming unverified runtime success.
- No CUDA installation, model inference, live research, narration, rendering, or pilot success is claimed until notebook output confirms it.

## 2026-12-27 — Runtime safeguards and resumable generation
- Check llama.cpp GPU-offload support before downloading the 5.78 GB GGUF, avoiding a large download when the Python binding is CPU-only or cannot access CUDA.
- Add a minimal chat-inference smoke test immediately after model loading to validate the GGUF chat template before production calls.
- Add validated per-stage checkpoint reuse and `studio.resume_episode(path)` for interrupted creative generation.
- Fingerprint narration scripts and structured render inputs so interrupted runs can reuse compatible audio/video rather than regenerate them unnecessarily.
- Add source-fingerprint regression tests for render-cache invalidation.
- Add unit tests for model output handling and checkpoint recovery, plus GitHub Actions coverage on Python 3.10–3.12.
- Make CUDA source compilation an explicit opt-in so a missing prebuilt wheel does not silently consume the Kaggle session. Add notebook syntax and preflight-guard tests.
- Align storyboard instructions and the visual bible with the renderer's 24 fps first-pilot baseline to avoid a 30/24 fps specification mismatch.
- Kaggle GPU execution and the first end-to-end draft remain unverified until the operator runs the notebook.

## 2026-12-27 — Project foundation
- Established the fictional absurdist animated explainer channel concept.
- Recorded global English-speaking audience, faceless presentation, and growth-first business objective.
- Wrote the Studio Constitution and Creative, Story, Visual/Animation, and Audio Bibles.
- Defined one-model/multiple-role orchestration, Python coordination, Blender/vector animation, TTS, and FFmpeg assembly as initial architecture.
- Added story and storyboard JSON schemas.
- Added dated model/runtime research and a weekly maintenance process.
- Explicitly reserved all creative judgement of completed videos to the human operator.
- Added a weekly research-review reminder workflow.
- No production code or pilot video has been implemented.

- Hardened weekly research workflow to avoid duplicate open review issues and added GitHub's schedule inactivity caveat.

- Removed the unrequested weekly scheduled research-review workflow; research maintenance is now on demand.
- Repository documentation is intended as the local model's operating knowledge, not a substitute for runtime context loading.

## 2026-12-27 — Initial model scaffold
- Added model-facing AGENTS.md and a local knowledge loader for the Constitution and stage-relevant bibles.
- Added Qwen3.5-9B 4-bit inference runtime using the current Transformers main branch.
- Added staged creative pipeline: idea generation, story creation, written-story revision, storyboard, and production direction.
- Added resumable episode project storage and a persistent Google Colab notebook.
- Removed the unrequested scheduled workflow and made research maintenance on demand.
- GPU execution and end-to-end rendering have not yet been verified or implemented.

- Expanded the first pipeline through SVG vector assets, deterministic animation, Kokoro narration, and FFmpeg assembly; updated handoff to mark live execution as pending.

- Added a lightweight DDGS search adapter and local-model research-brief stage; idea generation can now use current source snippets instead of relying only on model memory.

- Improved FFmpeg assembly to preserve both full narration and full storyboard duration by padding the shorter stream rather than truncating content.
- Clarified the future-session instructions: prohibit image/video generation models, not the conventional rendering of animation.

## 2026-12-27 — Move primary runtime to Kaggle
- Switched from the Colab Transformers/bitsandbytes plan to a Qwen3.5-9B Q4_K_M GGUF model loaded through llama.cpp CUDA.
- Added the Kaggle notebook with GPU setup, live research, production pipeline, and restoration of prior notebook-output workspace.
- Moved model cache and episode artifacts into a persistent Kaggle workspace.
- Removed the old Colab notebook and its Transformers/bitsandbytes requirements.
- Live GPU/model/render execution remains unverified.

- Updated AGENTS.md and the local knowledge loader so the model reads the entire project handbook locally and injects only stage-relevant material into each call.
