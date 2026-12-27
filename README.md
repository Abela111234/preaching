# Fictional Animation Studio

> A one-person, AI-operated production studio for original, absurd, animated short-form stories.

**Status:** First Kaggle GPU run underway; accelerator enabled, runtime checks pending  
**Last updated:** 2026-12-27  
**Channel name:** Not chosen  
**Audience:** Global, primarily English-speaking  
**Objective:** Audience growth first; revenue as the business develops  
**Final creative authority:** The human operator

## Welcome — start here

This repository is the studio's durable memory. It preserves the entire project across ChatGPT sessions, model changes, notebook resets, and context-window limits.

This is fictional entertainment, not a science-education project, documentary channel, or personal-brand project. The operator's personal interests are not the channel's creative brief.

## The concept

Make completely fictional, deliberately absurd stories and present them with the confident, detailed pacing of an explainer.

Example: A person spits out chewing gum. It hardens overnight. A secret collection team retrieves it. A luxury company melts it into a limited-edition sneaker line and sells each pair for an outrageous price. The original person gets nothing.

The appeal is the strange premise, the escalating chain of events, straight-faced narration, and the payoff viewers want to wait for.

## Run the studio on Kaggle

**Primary notebook:** [Studio_Kaggle.ipynb](notebooks/Studio_Kaggle.ipynb)

[Download the Kaggle notebook](https://raw.githubusercontent.com/Abela111234/preaching/main/notebooks/Studio_Kaggle.ipynb) and import it into Kaggle Notebooks (Code → New Notebook → Import Notebook). In Notebook Settings, enable **Internet** and choose **Accelerator → GPU**.

The notebook uses:
- **Qwen3.5-9B Q4_K_M GGUF**, loaded through CUDA-enabled llama.cpp.
- A single resident model for all specialist roles.
- Python orchestration and the studio's model-facing knowledge files.
- Live search and local research synthesis.
- Original SVG asset source, deterministic vector animation, Kokoro narration, and FFmpeg assembly.

The setup checks Python/GPU compatibility and attempts a prebuilt CUDA wheel first. It does not compile llama.cpp from source unless you deliberately enable that expensive fallback in the notebook.

The Q4_K_M model file is approximately 5.8 GB. It is downloaded once into the studio workspace. To reuse it across Kaggle sessions, use **Save Version → Quick Save** after a run, confirm the saved version includes studio_workspace under Output, and attach that output through **Input → Add Input → Notebooks** in the next session. The first setup cell restores the model cache and episode projects from the attached workspace.

For the first run, execute **code cells 2 → 4 → 6 → 8**, individually and in order. Stop after cell 8; do not run cell 10 until you have read the six generated ideas and chosen the premise yourself. Cell 12 is the workspace/disk audit to run after production. The exact procedure, expected outputs, failure safeguards, and evolving live checklist are recorded in [docs/11-kaggle-first-run-log.md](docs/11-kaggle-first-run-log.md).

Kaggle notebook outputs support up to 20 GB of saved files. Keep the workspace under that limit. GPU access and weekly usage quota are controlled by Kaggle and can vary.

## Non-negotiable: the operator is the only creative judge

The system must not grade, score, approve, reject, or decide whether a finished video is good or publishable. It must not auto-publish.

Objective technical diagnostics are allowed: missing files, failed renders, invalid dimensions, absent audio/video streams, or a corrupted export. These are technical facts, not creative evaluations.

The system hands the finished draft to the operator. **Only the operator decides whether it is finished, needs changes, or should be discarded.**

Read [The Studio Constitution](docs/01-studio-constitution.md).

## Read in this order

1. [Current state and handoff](CURRENT_STATE.md)
2. [Model operating instructions](AGENTS.md)
3. [Studio Constitution](docs/01-studio-constitution.md)
4. [Creative Bible](docs/02-creative-bible.md)
5. [Story Bible](docs/03-story-bible.md)
6. [Visual and Animation Bible](docs/04-visual-animation-bible.md)
7. [Audio Bible](docs/05-audio-bible.md)
8. [Production Architecture](docs/06-production-architecture.md)
9. [Operating Workflow](docs/07-operating-workflow.md)
10. [Model and Runtime Research](docs/08-model-and-runtime-research.md)
11. [Research and Maintenance](docs/09-research-and-maintenance.md)
12. [Human Control](docs/10-human-control.md)
13. [Roadmap](ROADMAP.md)
14. [Kaggle first live-run log](docs/11-kaggle-first-run-log.md)

The [agent role prompts](prompts/agent-roles.md) and [schemas](schemas/) define the interfaces between production stages.

## How the model uses this repository

GitHub is the canonical source for the Constitution, bibles, prompts, schemas, and code. Each Kaggle session clones the repository into the local workspace. The knowledge loader reads the Markdown library and injects the Constitution, current project state, Creative Bible, stage-relevant bibles, and exact role prompt into each generation call.

The runtime does not waste context by stuffing every technical document into every prompt. All documents are locally available; only the material relevant to the current stage is included.

## One-video workflow

Research → ideas → story architecture → scriptwriting → written-story revision → storyboard → SVG assets → vector animation → narration → FFmpeg assembly → technical diagnostics → draft delivery.

The system is built once. Each new video is a new project run, not a rebuild. If creative generation is interrupted, call `studio.resume_episode(<episode-folder>)`; valid saved stage outputs are checked against their JSON schemas and reused. Narration and the full vector render are also reused when their source fingerprints still match; use `studio.render_episode(<episode-folder>, force=True)` to rebuild media intentionally.

## Repository structure

- AGENTS.md — model-facing operating instructions.
- docs/ — Constitution, bibles, architecture, workflow, and research.
- prompts/ — specialist role instructions.
- schemas/ — structured stage outputs.
- studio/ — model runtime, knowledge loader, project storage, research, rendering, audio, and assembly.
- notebooks/ — primary Kaggle notebook.
- CURRENT_STATE.md — session handoff and current truth.
- docs/11-kaggle-first-run-log.md — exact Kaggle first-run cell sequence, results checklist, and context-window handoff.
- ROADMAP.md — implementation order.
- CHANGELOG.md — durable project history.

Large model weights and rendered media do not belong in Git history. The Kaggle notebook workspace stores the GGUF cache and episode artifacts, and can be reattached as a notebook output in later sessions.

## Continuing in a new ChatGPT session

Provide this repository URL and ask the new session to read README.md, CURRENT_STATE.md, docs/11-kaggle-first-run-log.md, AGENTS.md, the Constitution, relevant bibles, architecture, prompts, schemas, and ROADMAP.md. It must verify the live code before claiming it works, preserve the rule that the operator alone judges finished videos, and update the project docs and changelog after meaningful changes.

## Project discipline

For every meaningful update:
1. Change the relevant source-of-truth document.
2. Update CURRENT_STATE.md when the stage or next action changes.
3. Add an entry to CHANGELOG.md.
4. Add dated official links for volatile technical claims.
5. Keep decisions, assumptions, and unresolved questions distinct.

Improve the system through actual production experience. Do not endlessly change tools before making a pilot.
