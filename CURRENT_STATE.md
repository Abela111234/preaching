# Current State and Session Handoff

**Last updated:** 2026-12-27  
**Phase:** First implementation — ready for a live notebook run  
**Implementation:** Initial end-to-end creative-to-draft pipeline committed; live GPU execution remains unverified  
**Channel brand:** Undecided  
**Creative authority:** Human operator only

## Project summary

Build a one-person, AI-operated studio that creates original fictional absurdist animated explainer-style stories for a global English-speaking short-form audience. Stories are deliberately made up and built around strange premises, escalating causal chains, confident narration, and entertaining payoffs. A self-hosted open-weight model handles research support, ideas, writing, storyboarding, and production planning. Python, original SVG assets, a deterministic vector renderer, local TTS, and FFmpeg handle the production work. The business objective is audience growth and eventual revenue, not personal expression or a channel tied to the operator's interests.

## Confirmed decisions

| Area | Decision |
|---|---|
| Content | Completely fictional, absurd mini-stories in an explainer/storytelling format |
| Reference premise | Spat gum is secretly collected, turned into luxury limited-edition shoes, sold at a premium, and the original person receives nothing |
| Audience | Global, primarily English-speaking |
| Presentation | Faceless |
| Main format | Animated short-form videos |
| Business objective | Growth first; eventual monetization |
| Visual media | No AI-generated images or video; use model-authored SVG/code, original assets, and conventional animation |
| AI work | Research support, ideation, writing, story revision, storyboarding, vector asset source, narration, and production planning |
| Model | Qwen/Qwen3.5-9B, initially loaded in 4-bit NF4 mode |
| Hosting | Google Colab GPU notebook with the repository cloned into persistent Google Drive storage |
| Persistence | Save code, prompts, schemas, docs, episode files, and outputs to Drive |
| Finished-video judgement | Exclusively the operator's decision; no AI scoring, approval, rejection, or publishability judgement |
| Diagnostics | Objective technical faults only; no subjective creative evaluation |

## Media interpretation

The visual pipeline uses no text-to-image or text-to-video generation. The model writes original SVG vector source and scene instructions; deterministic code renders and animates them.

Local synthetic narration is implemented with Kokoro-82M because the operator requested automated narration. If the operator intends “no AI-generated media” to prohibit synthetic audio as well as generated images/video, disable Kokoro and substitute recorded narration. This is the one remaining interpretation to confirm before treating TTS as a permanent rule.

## What the repository currently implements

- `AGENTS.md`: model-facing entry point and precedence rules.
- `studio/knowledge.py`: loads the complete Markdown knowledge library locally and injects the Constitution plus stage-relevant bibles and role prompts into each model call.
- `studio/model.py`: loads Qwen3.5-9B using the current Hugging Face Transformers main branch, 4-bit NF4 quantization, and thinking-mode generation.
- `studio/pipeline.py`: live research brief → ideas → story architecture → separate scriptwriting → written-story revision → storyboard → production direction → SVG assets.
- `studio/storage.py`: creates episode folders, stores stage artifacts, and maintains a manifest.
- `studio/audio.py`: local Kokoro narration, generated on CPU to avoid competing with the resident LLM for GPU memory.
- `studio/renderer.py`: deterministic Python/Pillow/CairoSVG layer animation from model-authored SVG assets and shot timing.
- `studio/assemble.py`: FFmpeg video/audio assembly and objective export diagnostics.
- `notebooks/Studio_Colab.ipynb`: persistent Drive setup, repository sync, model load, idea generation, episode production, rendering, narration, and final MP4 display.

The model and render pipeline have been committed but have not been executed against a live GPU or end-to-end notebook session. A network restriction in the current editing environment prevented cloning the repository for local syntax and runtime checks. Do not claim the first video has rendered yet.

## Current technical references

Checked on 2026-12-27:
- Qwen3.5-9B model card and official Transformers instructions: https://huggingface.co/Qwen/Qwen3.5-9B
- Qwen3.6-27B is a much larger candidate for later hardware; it is not the free-notebook starting model: https://huggingface.co/Qwen/Qwen3.6-27B
- Hugging Face current Transformers main branch is required by the Qwen3.5 model card: https://github.com/huggingface/transformers
- Bitsandbytes 4-bit quantization docs: https://huggingface.co/docs/transformers/en/quantization/bitsandbytes
- Kaggle official GPU availability and quota docs: https://www.kaggle.com/docs/efficient-gpu-usage and https://www.kaggle.com/docs/notebooks
- Colab free-resource limits: https://research.google.com/colaboratory/faq.html
- Kokoro-82M official model card and usage: https://huggingface.co/hexgrad/Kokoro-82M
- Blender Python API: https://docs.blender.org/api/current/
- FFmpeg project: https://github.com/FFmpeg/FFmpeg

These are dated snapshots, not permanent assumptions. Verify them before changing dependencies or infrastructure.

## Knowledge handling

GitHub is the canonical source for the Constitution, bibles, prompts, schemas, and code. The notebook clones/syncs the repository into `Google Drive/MyDrive/FictionalAnimationStudio/source`. The model reads those files locally; it does not need to fetch the repository for every video.

The knowledge loader caches every Markdown document in memory. Each generation call receives the Constitution, the Creative Bible, the relevant stage bibles, and the exact role prompt. Unrelated technical documentation remains locally accessible but is not injected into every prompt, conserving context and memory.

There is no scheduled research workflow or automatic recurring issue creation. Updates are on demand or when an active implementation decision requires current verification.

## Next actions

1. Open the Colab notebook and run the setup/model-load cells on an assigned GPU.
2. Run one complete episode and resolve any model-loading, SVG, TTS, or FFmpeg compatibility problems found in the actual runtime.
3. Watch the draft and decide what should change; the system must not grade or approve it.
4. Improve SVG asset quality, character reuse, scene transitions, and timing based on the operator's direction.
5. Improve source quality filters and add direct source-page reading where snippets are insufficient; the current DDGS adapter supplies search-result titles and snippets.
6. Consider Kaggle as an alternate runtime after the Colab version works, keeping the same Drive/repository/project layout where practical.

## New-session handoff

Start at README.md, then read this file, AGENTS.md, the Studio Constitution, relevant bibles, architecture, prompts, schemas, and ROADMAP.md. Continue with the Next actions above. Verify the actual code and GPU behavior before claiming successful inference or rendering. The operator alone decides the quality and publication status of a completed video.
