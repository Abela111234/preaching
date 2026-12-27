# Production Architecture

## 1. Design goal

Convert a short story brief into a complete editable animated video project. The model is the creative/planning engine. It outputs structured instructions and code; deterministic tools execute them.

## 2. Pipeline

Research → concept → story → script → storyboard → asset manifest → scene specification → animation code/instructions → render → narration/audio → edit/assemble → objective technical diagnostics → draft delivery.

## 3. One model, multiple roles

Start with one loaded Qwen3.5-9B Q4_K_M GGUF through llama.cpp CUDA and use separate prompts, context packets, and output schemas for each role. This avoids loading multiple models at once on a limited GPU.

Roles may include research analyst, premise generator, story architect, scriptwriter, storyboard director, asset planner, animation engineer, and production coordinator.

These are role-specialized calls to one shared model, not separate trained agents. Save every stage's inputs and outputs.

## 4. Research retrieval versus local reasoning

A local LLM does not automatically know current events. For current trends, model releases, platform limits, or real-world facts, provide current source material through a retrieval/research step.

Separate:
- Research retrieval: DDGS metasearch results, official docs, web search, model cards, release notes, creator reports. The current first pass provides titles and snippets; direct page extraction can be added where the snippet is not enough.
- Local reasoning: summarize source packets, develop story angles, draft scripts, and create structured outputs.

Record source URL, publisher/title, published or updated date when available, retrieval date, and supported claim. Fictional stories may use real-world research for inspiration but must distinguish fact from invention.

## 5. Python orchestration

Python should:
- Load configuration and check GPU memory.
- Load the model once per session.
- Apply the correct chat template and generation settings.
- Pass role prompts and structured inputs.
- Parse and validate JSON.
- Save every stage and checkpoint.
- Resume from the last completed stage.
- Call asset builders and renderers.
- Track subprocess status and logs.
- Assemble the final output.
- Run technical integrity checks.
- Deliver project files and draft to the operator.

Use explicit stage states: pending, running, completed, failed. A failure must preserve inputs and logs and allow resumption without rerunning the whole project.

## 6. Replaceable model adapter

The model interface should handle model/tokenizer loading, chat templates, generation controls, structured output parsing, and metadata logging.

Record model ID/revision, quantization, runtime, generation settings, and software versions. Do not hard-code all orchestration to one model.

## 7. Structured stage contracts

Use schemas for story package, storyboard, asset manifest, scene specification, render manifest, and project manifest. Extend schemas when a real production requirement appears.

The renderer must never need to infer timing, asset IDs, or character identity from unstructured prose.

## 8. Visual layer

Maintain reusable character definitions, rigs, environment templates, props, camera utilities, typography/caption components, and scene render functions.

Choose vector/SVG or Blender per shot. A simple diagram should not be forced into 3D.

## 9. Audio layer

Use a separate TTS adapter if synthetic audio is enabled. Save audio segments, text, model/voice ID, parameters, and scene linkage. Keep music and effects separate until final assembly.

## 10. Editing layer

Use Blender to render scenes and FFmpeg for stream probing, scene concatenation, narration timing, audio mixing, subtitles, transitions, scaling, and encoding.

## 11. Project persistence

Each video gets a project folder, for example:

~~~text
projects/
  2026-12-27_gum-sneaker/
    brief.json
    research/
    concept/
    story/
    storyboard/
    assets/
    scenes/
    audio/
    renders/
    edit/
    export/
    logs/
    manifest.json
~~~

Save scripts, prompts, structured story data, source code, asset manifests, audio settings, renders, final export, and logs.

Do not rely on a notebook's temporary filesystem. Persist work after every stage. A new session must recover the last completed stage.

## 12. Runtime separation

Use CPU for prompts, project files, and preparation whenever practical. Use GPU for LLM inference and GPU rendering only when needed.

Kaggle is the primary execution environment, not a permanent model server. The GGUF model cache and episode projects are saved in the notebook output workspace and reattached as an input in a later session. Keep provider-specific setup isolated so another runtime can be added without rewriting the creative system.

## 13. Diagnostics only

Allowed: missing file, failed process, invalid JSON, absent stream, wrong dimensions, corrupt export, or timeline mismatch.

Forbidden: AI video judge, creative score, publishability classifier, automatic creative rejection, or approval gate.

## 14. Build order

Model load → role prompts/JSON → persistence/checkpoints → one vector animation → TTS if allowed → FFmpeg assembly → technical checks → one pilot → expand only after the pilot.
