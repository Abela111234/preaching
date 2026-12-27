# Roadmap

This roadmap tracks implementation truth. A checked item means the code or notebook exists, not that live Kaggle execution has been proven.

## Phase 0 — Project decisions
- [x] Define the absurd fictional animated explainer concept.
- [x] Confirm faceless, global English-language audience and growth-first objective.
- [x] Establish no AI-generated images or video.
- [x] Establish operator-only creative judgement.
- [x] Select Qwen3.5-9B Q4_K_M GGUF as the initial model file.
- [x] Select llama.cpp CUDA as the initial inference backend.
- [x] Select Kaggle Notebooks as the primary GPU runtime.
- [x] Design a saved Kaggle notebook-output workspace for model cache and episode artifacts.

## Phase 1 — Initial model and creative pipeline
- [x] Add model-facing AGENTS.md.
- [x] Load repository documents locally and inject the Constitution and relevant bibles.
- [x] Add one resident Qwen model runtime with role-specific generation profiles.
- [x] Add Python stage orchestration and JSON schemas.
- [x] Add episode folders, manifests, and per-stage persistence.
- [x] Resume interrupted creative generation from validated saved stage outputs.
- [x] Reuse narration and full vector renders when source fingerprints and export settings match.
- [x] Add lightweight Python CI and CPU-only unit tests for the runtime and checkpoint recovery.
- [x] Add live search and a structured research brief.
- [x] Add a Kaggle notebook with workspace restoration.
- [ ] Run the Q4 model in the user's live Kaggle GPU session and resolve compatibility issues.

## Phase 2 — First complete draft
- [x] Implement story architecture, scriptwriting, and written-story revision.
- [x] Implement storyboard and production planning.
- [x] Implement original SVG asset generation.
- [x] Implement deterministic vector animation rendering.
- [x] Implement local Kokoro narration.
- [x] Implement FFmpeg assembly and objective technical diagnostics.
- [ ] Run the complete pipeline once in Kaggle and resolve runtime/audio/render problems.
- [ ] Operator watches the draft and decides what to change.

## Phase 3 — Improve production after the first draft
- [ ] Improve reusable character/asset consistency.
- [ ] Add better scene transitions, camera motion, timing, and motion variety.
- [ ] Add reusable backgrounds, props, and effects.
- [ ] Add optional Blender scenes only where a particular story benefits from 3D.
- [ ] Add music and sound-effect asset management.
- [ ] Improve resumability at individual scene/render boundaries.
- [ ] Reduce generation/render time without unnecessarily reducing creative range.

## Phase 4 — Research and story diversity
- [ ] Add direct source-page extraction where search snippets are insufficient.
- [ ] Improve source filtering and query diversity.
- [ ] Improve long-term episode memory and premise variation.
- [ ] Keep technical research on demand, not scheduled.

## Phase 5 — Channel launch
- [ ] Choose channel name, handle, and visual brand.
- [ ] Produce an initial batch of original episodes.
- [ ] Publish and cross-post manually.
- [ ] Use audience analytics to inform business strategy; never automate creative approval.
