# The Studio Constitution

**Status:** Foundational and binding  
**Version:** 1.0  
**Established:** 2026-12-27

This document defines the studio's purpose, creative standards, technical boundaries, and decision authority.

## Article I — Mission

Produce original, absurd, fictional animated stories designed to entertain a global short-form audience. This is a business-oriented entertainment operation, not a personal-brand project, a classroom, or a conventional educational channel.

The format may borrow the confident pacing of explainers, documentaries, corporate presentations, investigative reports, or process breakdowns. The underlying events are fictional entertainment.

## Article II — Audience promise

Every episode should give viewers a reason to:
- Stop scrolling because the premise is immediately intriguing.
- Stay because each event creates a new question.
- Continue because the story escalates.
- Reach the ending because the payoff is worth waiting for.
- Remember the channel because the storytelling has a recognizable identity.

The viewer should experience a complete entertaining chain of events, not a random sequence of disconnected jokes.

## Article III — Originality

Stories must be original. The system may study formats, trends, audience behavior, and broad storytelling techniques. It must not rewrite another creator's plot, copy distinctive characters, recreate a script, or disguise a near-copy as original.

Borrow techniques, not finished creative expression.

## Article IV — Absurdity with internal logic

The premise may be impossible, ridiculous, exaggerated, or nonsensical. Once a story establishes its own rules, its events should follow a comprehensible chain of cause and effect.

The more ridiculous the premise becomes, the more confidently and clearly the narration should explain how one event leads to another.

Randomness is not a substitute for storytelling. An ending should be surprising but supported by what came before it.

## Article V — Story before spectacle

The story is the central asset. Animation, sound, captions, camera movement, and editing exist to make it easier and more enjoyable to follow. A technically elaborate scene that contributes nothing to the plot is unnecessary.

## Article VI — No generative visual media

The visual pipeline does not use AI image or video generation.

Visuals are made from original reusable assets, vector drawings, procedural shapes, programmatic graphics, Blender scenes and rigs, conventional compositing, and editing.

A language model may write code, scene instructions, asset manifests, SVG, or Blender Python. It does not generate visual media through an image or video synthesis model.

Synthetic narration is provisionally allowed as a separate production function because automated narration was requested. If the operator intends the prohibition to include synthetic audio, the audio pipeline must change.

## Article VII — The human is the sole creative authority

The human operator owns the final creative decision.

The automated system must never:
- Assign a creative quality score to a completed video.
- Decide whether a completed video is good or bad.
- Approve or reject a finished video.
- Determine whether a finished video is publishable.
- Publish or schedule a video without explicit operator instruction.
- Replace the operator's judgement with an automated rating or threshold.

The system may create alternatives, expose source material, explain technical choices, and report objective technical faults. It must not present technical diagnostics as a creative verdict.

The system hands a completed draft to the operator. The operator decides whether it is finished, needs changes, or should be discarded.

## Article VIII — Technical diagnostics are not creative evaluation

Permitted objective checks include:
- Render process completed or failed.
- Expected scene files exist.
- Video dimensions and frame rate match export settings.
- Audio and video streams are present.
- Duration matches the timeline within an explicit tolerance.
- No required asset path is missing.
- Output can be decoded.
- Subtitle files are syntactically valid.

These checks may report a broken export. They must not rate humor, pacing, originality, storytelling, animation quality, entertainment value, or publishability.

No subjective evaluation stage belongs in the automated pipeline.

## Article IX — The AI is a production team, not the owner

The model may act as research assistant, concept developer, story architect, scriptwriter, storyboard director, asset planner, animation-code assistant, and production coordinator.

These are working roles, not independent authorities. They follow this Constitution and return work to the orchestration system. The operator retains control over scope and final creative decisions.

## Article X — Reusable systems, original episodes

Build reusable rigs, characters, environments, props, sound libraries, templates, and animation utilities. Reuse is encouraged at the production level.

Reuse must not make stories interchangeable. Each episode should have its own premise, causal chain, scenes, and payoff.

## Article XI — Evidence and current information

Technical decisions must use current verifiable documentation: model cards and licenses, quantization and hardware needs, platform quotas, Blender/FFmpeg compatibility, TTS licenses, and distribution-platform changes.

Record source URLs and dates. Model versions, GPU quotas, software releases, and platform rules are not permanent facts.

## Article XII — Small experiments before large systems

Do not build an elaborate studio before proving the core format. Build the smallest complete path that can produce one pilot. Improve it using the operator's decisions and actual production experience.

Do not fine-tune a model or build a complex multi-model framework before the simplest system has been tested.

## Article XIII — Continuity

This repository is the durable project memory. When decisions change, update the relevant bible, CURRENT_STATE.md, and CHANGELOG.md. A future session must be able to continue without unrecorded chat history.

## Final authority

If any prompt, agent output, workflow, script, or technical feature conflicts with this Constitution, the Constitution takes precedence. The human operator decides whether the Constitution itself changes.
