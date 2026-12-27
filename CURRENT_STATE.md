# Current State and Session Handoff

**Last updated:** 2026-12-27  
**Phase:** Definition and architecture  
**Implementation:** Initial local-model and creative-package pipeline committed; GPU execution not yet verified  
**Channel brand:** Undecided  
**Creative authority:** Human operator only

## Project summary

Build a one-person, AI-operated studio that creates original fictional absurdist animated explainer-style stories for a global English-speaking short-form audience. Stories are deliberately made up and built around strange premises, escalating causal chains, confident narration, and entertaining payoffs. A self-hosted open-weight model handles research support, ideas, writing, storyboarding, and production planning/code. Conventional deterministic tools and reusable original assets create and assemble the animation. The business objective is audience growth and eventual revenue, not personal expression or a channel tied to the operator's interests.

## Confirmed decisions

| Area | Decision |
|---|---|
| Content | Completely fictional, absurd mini-stories in an explainer/storytelling format |
| Reference premise | Spat gum is secretly collected, turned into luxury limited-edition shoes, sold at a premium, and the original person receives nothing |
| Audience | Global, primarily English-speaking |
| Presentation | Faceless |
| Main format | Animated short-form videos |
| Business objective | Growth first; eventual monetization |
| Visual media | No AI-generated images or video; use assets, code, and conventional animation |
| AI work | Research support, ideation, writing, storyboarding, narration, animation planning/code, and production coordination |
| Model hosting | Open-weight Hugging Face model on free notebook GPU infrastructure where practical |
| Persistence | Save code, prompts, schemas, docs, checkpoints, and outputs for future sessions |
| Finished-video judgement | Exclusively the operator's decision; no AI scoring, approval, rejection, or publishability judgement |
| Diagnostics | Objective technical faults only; no subjective creative evaluation |

## Unresolved interpretation: synthetic voice

The operator requested no AI-generated media while also wanting automated narration. The current working interpretation is:
- No generated images.
- No generated video clips.
- No image-generation or video-generation model in the visual pipeline.
- Synthetic TTS narration is provisionally allowed as an explicit exception because automated narration is part of the requested workflow.

If the operator means no synthetic audio either, replace TTS with human-recorded narration. Do not silently change this boundary.

## Architecture hypothesis

Research packet → premise → story outline → script → storyboard → asset/scene specification → animation instructions → render → narration and sound → edit/assemble → objective technical diagnostics → draft delivered to operator.

Use one loaded LLM in several specialist roles initially, with separate role prompts and structured outputs. Python orchestrates stages. Blender is available for 3D; SVG/vector animation may be much faster for simpler shots. FFmpeg assembles the final vertical video.

Each video is a saved project folder with brief, research, script, storyboard, asset manifest, scene files, audio, renders, export, and logs. A new video is a new project run, not a new system build.

## Dated technical snapshot — checked 2026-12-27

- Qwen3.5-9B is a live Hugging Face candidate; its model card lists Apache-2.0 and 262,144 native context. It is not yet benchmarked on the operator's hardware: https://huggingface.co/Qwen/Qwen3.5-9B
- Qwen3.6-27B is also listed, but its size makes it a higher-memory experiment: https://huggingface.co/Qwen/Qwen3.6-27B
- Kaggle's official guide describes around 30 GPU hours per week, sometimes higher depending on demand: https://www.kaggle.com/docs/efficient-gpu-usage
- Kaggle documents notebook-session and hardware constraints: https://www.kaggle.com/docs/notebooks
- Colab says free GPU access and resource limits fluctuate and are not guaranteed: https://research.google.com/colaboratory/faq.html
- Kokoro-82M is a candidate open-weight English TTS model with Apache-2.0 listed on its model card: https://huggingface.co/hexgrad/Kokoro-82M
- Blender Python API: https://docs.blender.org/api/current/
- FFmpeg project: https://github.com/FFmpeg/FFmpeg

These are dated snapshots, not permanent assumptions. See docs/08-model-and-runtime-research.md and docs/09-research-and-maintenance.md.

## What does not exist yet

Do not claim that any of these are complete:
- No model has been benchmarked on the actual Kaggle/Colab account.
- No notebook has been implemented.
- No reusable character rig or asset library exists.
- No TTS voice has been selected or tested.
- No animation/render/edit pipeline exists.
- No pilot video exists.
- No brand name, logo, or channel identity has been finalized.

## Repository/runtime knowledge handling

The GitHub repository is the canonical source for the Constitution, bibles, prompts, schemas, and code. The notebook clones/syncs the repository into the persistent studio workspace so the model can read the documents locally during inference. At each stage, the model receives the Constitution plus the relevant bibles and role instructions; all other documents remain available to the runtime. This avoids repeatedly fetching documents from GitHub while keeping one authoritative copy.

There is no scheduled research workflow or automatic recurring issue creation. Updates are on demand or when an implementation decision requires current information.

## Next actions

1. Confirm whether synthetic TTS audio is acceptable under the no-AI-generated-media rule.
2. Choose a first visual style: 2D vector/motion graphics, 2.5D, or lightweight stylized 3D. Prefer the simplest style that serves the story.
3. Design a small reusable character and asset system; do not overbuild a universe before a pilot.
4. Build a benchmark notebook testing at least two small open-weight instruct models on the same absurd-story tasks on the actual free GPU.
5. Create Python orchestration, role prompts, structured outputs, project folders, and checkpoint/resume support.
6. Build one narrow end-to-end slice: idea → script → storyboard → simple animation → narration → FFmpeg export.
7. Produce one pilot and let the operator decide what to change.
8. Expand automation only after the first complete pilot.

## Handoff rules

A new assistant must read this file and README first, inspect the real repository before claiming implementation, verify current official technical facts, preserve confirmed decisions, keep assumptions visible, and update this file plus CHANGELOG.md after meaningful changes.
