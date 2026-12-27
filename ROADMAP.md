# Roadmap

Build the smallest complete studio first. Do not overbuild before the first pilot.

## Phase 0 — Decisions
- [x] Define absurd fictional animated explainer concept.
- [x] Confirm faceless, global English-language audience and growth-first objective.
- [x] Establish no AI-generated visual media.
- [x] Establish operator-only creative judgement.
- [ ] Confirm whether synthetic narration audio is allowed.
- [ ] Choose first visual style: 2D vector, 2.5D, or lightweight 3D.
- [ ] Choose a temporary narrator configuration.

## Phase 1 — Model/runtime benchmark
- [ ] Create Kaggle notebook and Colab alternative.
- [ ] Check actual GPU availability and memory.
- [ ] Load at least two candidate open-weight models using practical quantization.
- [ ] Run identical creative and structured-output prompts.
- [ ] Save raw outputs, model revisions, and generation settings.
- [ ] Choose a model based on actual studio tasks and hardware.

Deliverable: repeatable benchmark and working inference notebook.

## Phase 2 — Software foundation
- [ ] Python package and configuration.
- [ ] Model adapter.
- [ ] Prompt loader and role orchestration.
- [ ] JSON schema validation.
- [ ] Project directory and checkpoint manager.
- [ ] Resume after runtime reset.
- [ ] Persist outputs after every stage.

Deliverable: idea-to-storyboard package.

## Phase 3 — Visual system
- [ ] Choose pilot visual style.
- [ ] Create one reusable protagonist and expression/action states if needed.
- [ ] Create a small prop/environment kit.
- [ ] Implement storyboard-to-scene rendering.
- [ ] Save editable source files.

Deliverable: reusable, non-generative animation foundation.

## Phase 4 — Narration and edit
- [ ] Resolve synthetic-audio decision.
- [ ] Benchmark local TTS if allowed.
- [ ] Implement narration segmentation and timing.
- [ ] Add sound-effect/music asset management.
- [ ] Implement FFmpeg assembly/export.
- [ ] Add objective technical diagnostics only.

Deliverable: complete vertical video export.

## Phase 5 — Pilot
- [ ] Produce one absurd fictional episode.
- [ ] Render all scenes.
- [ ] Assemble narration, sound, captions, and animation.
- [ ] Deliver editable project and draft to operator.
- [ ] Operator decides what to change or whether to keep it.

Deliverable: first complete pilot.

## Phase 6 — Throughput
After the pilot, expand asset library, render resumability, scene templates, camera utilities, automation, export presets, and episode index.

## Phase 7 — Channel launch
Choose the channel brand/handle, prepare channel profile, produce a small launch batch, publish/cross-post manually, and use platform analytics to inform business strategy. Analytics never approve or reject individual videos.
