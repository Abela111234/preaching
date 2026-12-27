# Fictional Animation Studio

> A one-person, AI-operated production studio for original, absurd, animated short-form stories.

**Status:** Initial implementation committed; live Colab execution pending  
**Last verified:** 2026-12-27  
**Channel name:** Not chosen  
**Audience:** Global, primarily English-speaking  
**Objective:** Audience growth first; revenue as the business develops  
**Final creative authority:** The human operator

## Welcome — start here

This repository is the studio's durable memory. It is designed to preserve the whole project across ChatGPT sessions, model changes, context-window limits, and changes in GPU availability.

This is not a science-education project, documentary channel, or personal-brand project. The content is fictional entertainment. The operator's personal interests are not the channel's creative brief.

## The concept

Make completely fictional, deliberately absurd stories and present them with the confident, detailed pacing of an explainer.

Example: A person spits out chewing gum. It hardens overnight. A secret collection team retrieves it. A luxury company melts it into a limited-edition sneaker line and sells each pair for an outrageous price. The original person gets nothing.

The appeal is the strange premise, the escalating chain of events, the straight-faced narration, and the payoff viewers want to wait for.

## What the studio does

The AI system performs the intellectual and production work:
1. Trend and premise research.
2. Idea generation and concept development.
3. Story architecture and scriptwriting.
4. Storyboarding and shot planning.
5. Asset planning and procedural asset creation.
6. Animation instructions and animation-code generation.
7. Narration writing and synthetic narration.
8. Scene rendering, sound assembly, editing, captions, and export.

The planned technical stack is a self-hosted open-weight language model from Hugging Face, a notebook GPU runtime where feasible, Python orchestration, original reusable assets, Blender or vector animation, a local TTS engine, and FFmpeg.

**No AI-generated images or video clips.** Visuals are built from original reusable assets, vector graphics, procedural elements, code, and conventional animation.

Synthetic narration is provisionally allowed because automated narration is part of the requested workflow. If “no AI-generated media” is meant to prohibit synthetic voices too, replace TTS with human-recorded narration. This interpretation is explicitly marked as unresolved in CURRENT_STATE.md and the Audio Bible.

## Non-negotiable: the operator is the only creative judge

The system must not grade, score, approve, reject, or decide whether a finished video is good or publishable. It must not auto-publish.

Objective technical diagnostics are allowed: missing files, failed renders, invalid dimensions, absent audio/video streams, or a corrupted export. These are technical facts, not creative evaluations.

The system hands the finished draft to the operator. **Only the operator decides whether it is finished, needs changes, or should be discarded.**

Read [The Studio Constitution](docs/01-studio-constitution.md).

## Run the first local model pipeline

Open the [Google Colab notebook](https://colab.research.google.com/github/Abela111234/preaching/blob/main/notebooks/Studio_Colab.ipynb). It clones this repository into persistent Google Drive storage. The model reads the local copies of AGENTS.md, the Constitution, and the stage-relevant bibles; the full document library remains available to the runtime. A first-pass DDGS web search now feeds source snippets into a local-model research brief before idea generation.

The first implementation runs Qwen3.5-9B in 4-bit mode and performs research, idea generation, story architecture, a separate scriptwriting pass, written-story revision, storyboarding, production direction, original SVG asset creation, vector animation, Kokoro narration, and FFmpeg assembly into a draft MP4. The code is committed but still needs its first live GPU run.

## Read in this order

1. [Current state and handoff](CURRENT_STATE.md)
2. [Studio Constitution](docs/01-studio-constitution.md)
3. [Creative Bible](docs/02-creative-bible.md)
4. [Story Bible](docs/03-story-bible.md)
5. [Visual and Animation Bible](docs/04-visual-animation-bible.md)
6. [Audio Bible](docs/05-audio-bible.md)
7. [Production Architecture](docs/06-production-architecture.md)
8. [Operating Workflow](docs/07-operating-workflow.md)
9. [Model and Runtime Research](docs/08-model-and-runtime-research.md)
10. [Research and Maintenance](docs/09-research-and-maintenance.md)
11. [Human Control](docs/10-human-control.md)
12. [Roadmap](ROADMAP.md)

The [agent role prompts](prompts/agent-roles.md) and [schemas](schemas/) define the interfaces between production stages.

## One-video workflow

The operator supplies an idea or asks for ideas. The local model works through specialist roles using separate prompts and structured outputs. It creates the concept, story, script, storyboard, scene descriptions, asset requirements, animation instructions, and narration. Python orchestrates the stages. Blender or a vector renderer creates the scenes. A local TTS engine creates narration if enabled. FFmpeg assembles scenes, narration, captions, music, and effects into a vertical video. The system saves project files and exports a draft.

The system is built once. Each new video is a new project run, not a rebuild.

## Continuing in a new ChatGPT session

Attach this repository or provide its GitHub URL, then give this instruction:

> Read README.md, CURRENT_STATE.md, the Studio Constitution, all relevant bibles, Production Architecture, Operating Workflow, Model and Runtime Research, Research and Maintenance, Human Control, and ROADMAP.md before proposing or changing anything. Treat this repository as the authoritative project memory. Check the current date and verify volatile technical facts from official sources. Do not ask me to repeat information already recorded. Preserve the rule that I alone judge finished videos: do not grade, approve, reject, or decide publishability. Do not use image-generation or video-generation models. Build visuals through original SVG assets, code, and conventional animation. Continue from the Next Actions in CURRENT_STATE.md. Update the relevant docs and CHANGELOG.md whenever project decisions or implementation change.

A future assistant must inspect the actual repository before claiming that code or systems exist.

## Repository structure

- docs/ — constitution, bibles, architecture, workflow, and research.
- AGENTS.md — model-facing entry point and operating instructions.
- prompts/ — specialist role instructions.
- schemas/ — machine-readable stage outputs.
- studio/ — local model runtime, knowledge loader, project storage, and creative pipeline.
- notebooks/ — hosted GPU notebook entry point.
- CURRENT_STATE.md — session handoff and current truth.
- ROADMAP.md — implementation order.
- CHANGELOG.md — durable decision and implementation history.

Do not store large model weights, rendered videos, or temporary media in ordinary Git history. Store source, prompts, schemas, documentation, and small reference files here. Put large model caches and video artifacts in persistent external storage and record their paths in project manifests.

## Current technical direction

- Main LLM: benchmark open-weight Hugging Face instruct models; Qwen3.5-9B is an initial candidate, not a permanent selection.
- Runtime: Kaggle Notebooks and Google Colab are initial free-compute candidates, not guaranteed always-on hosts.
- Orchestration: Python.
- Visual production: reusable original assets, SVG/vector animation, procedural graphics, and Blender where 3D is justified.
- Narration: open-weight local TTS, subject to the audio interpretation above.
- Editing/assembly: FFmpeg.
- Persistence: GitHub for code and documentation; external persistent storage for model caches and media.

The model runtime loads the Constitution and the relevant bibles for each stage. All documents remain available locally; only relevant material is injected into each prompt to conserve context.

## Project discipline

For every meaningful update:
1. Change the relevant source-of-truth document.
2. Update CURRENT_STATE.md when the project stage or next action changes.
3. Add an entry to CHANGELOG.md.
4. Add source links and dates for volatile claims.
5. Keep confirmed decisions, assumptions, and unresolved questions separate.

Improve the workflow through evidence and production experience. Do not endlessly change tools before making a pilot.
