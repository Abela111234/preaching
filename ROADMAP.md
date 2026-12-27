# Roadmap

This roadmap tracks implementation truth. A checked item means the code/document exists, not necessarily that it has been proven on a live GPU.

## Phase 0 — Project decisions
- [x] Define the absurd fictional animated explainer concept.
- [x] Confirm faceless, global English-language audience and growth-first objective.
- [x] Establish no AI-generated images or video.
- [x] Establish operator-only creative judgement.
- [x] Choose an initial Qwen3.5-9B 4-bit runtime configuration.
- [x] Choose an initial Colab + persistent Drive workspace.
- [ ] Confirm permanently whether synthetic narration is allowed under the media rule.

## Phase 1 — Initial model and creative pipeline
- [x] Add the model-facing AGENTS.md.
- [x] Load repository documents locally and inject Constitution plus stage-relevant bibles.
- [x] Add one Hugging Face model runtime with role-specific generation profiles.
- [x] Add Python stage orchestration and JSON schemas.
- [x] Add episode folders, manifests, and per-stage persistence.
- [x] Add a persistent Colab notebook.
- [ ] Run the model in the user's live Colab GPU session and resolve compatibility issues.

## Phase 2 — First video path
- [x] Implement written story revision (not rendered-video evaluation).
- [x] Implement storyboard and asset planning.
- [x] Implement original SVG asset generation.
- [x] Implement deterministic vector animation rendering.
- [x] Implement local Kokoro narration.
- [x] Implement FFmpeg assembly and objective technical diagnostics.
- [ ] Run the complete path once on Colab and resolve rendering/audio issues.
- [ ] Operator watches the draft and decides what to change.

## Phase 3 — Improve production after the first draft
- [ ] Improve reusable character rigs and character consistency.
- [ ] Add better scene transitions, camera motion, timing, and motion variety.
- [ ] Add reusable backgrounds, props, and effects.
- [ ] Add optional Blender scenes only where they improve a particular story.
- [ ] Add music and sound-effect asset management.
- [ ] Improve resumability at individual render-frame/scene boundaries.
- [ ] Reduce generation and rendering time without unnecessarily reducing creative range.

## Phase 4 — Research and story diversity
- [x] Add a lightweight live-search adapter and source packet.
- [x] Synthesize search snippets into a structured research brief and pass it into premise generation.
- [ ] Add direct source-page extraction where snippets are insufficient.
- [ ] Improve source quality filters and diversify search queries.
- [ ] Improve long-term episode memory and premise variation.
- [ ] Keep model/runtime research on demand rather than scheduled.

## Phase 5 — Channel launch
- [ ] Choose channel name, handle, and visual brand.
- [ ] Produce an initial batch of original episodes.
- [ ] Publish and cross-post manually.
- [ ] Use audience analytics to inform future business strategy, while leaving every creative judgement to the operator.
