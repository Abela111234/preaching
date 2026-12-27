# Operating Workflow

This is the repeatable procedure for one video after the studio system has been built.

## 1. Start a session

1. Start the selected notebook/runtime.
2. Sync or clone the studio repository.
3. Connect persistent storage.
4. Restore configuration and model cache if available.
5. Check GPU, VRAM, disk, and installed software.
6. Load the configured model once.
7. Resume an existing project or create a new one.

If a model download is required, report that clearly. Runtime resets must not erase saved project outputs.

## 2. Start a video project

Create a unique project ID and directory. Record creation date, seed idea, intended platform, target duration if supplied, model/software versions, and project status.

## 3. Research and concept

The system can find surprising objects, mechanisms, businesses, systems, current subjects, or cultural references. It generates distinct absurd premises, identifies the story engine, and records how each differs from previous episodes.

For any real-world fact used in the story, save source links and distinguish the fact from fictional invention. The operator may provide a seed idea or select a proposed concept.

## 4. Story development

Generate the premise, protagonist, goal, fictional rules, causal outline, escalation, false resolution, ending, and narration script.

The operator can change the premise, ask for alternatives, revise lines, or continue. No automatic quality score is produced.

## 5. Storyboard and production plan

Turn the script into timed shots and scenes. Identify characters, props, environments, camera framing and motion, character action, transitions, narration cues, and sound cues.

Save structured storyboard data and asset manifests. Reuse existing original assets where appropriate; create new assets when the story needs them.

## 6. Assets and scenes

Use the asset library first. Create new procedural/vector assets or Blender scene code only when needed. Keep them editable and reusable. Save source and logs before rendering.

## 7. Narration and sound

Prepare narration text, pronunciation hints, scene-linked segments, and timing. Generate local TTS if enabled. Add music and effects as separate assets with provenance recorded.

## 8. Render

Render scenes separately. Save every scene output. If one scene fails, preserve completed scenes and resume from the failed scene.

## 9. Assemble

FFmpeg combines scene videos, narration, music, effects, captions, transitions, and export settings. Preserve an editable project manifest and source scene files.

## 10. Technical diagnostics

Check only objective facts:
- Expected scene files exist.
- Scene files decode.
- Final file contains audio and video.
- Resolution and orientation match target.
- Duration matches the timeline within tolerance.
- Required assets and narration files exist.

These checks are not creative evaluation.

## 11. Deliver to the operator

Provide the draft video, project folder/archive, story and script, storyboard, asset manifest, render/assembly logs, and technical diagnostic report.

The operator watches the draft and decides whether to keep, revise, or discard it. The system does not decide.

## 12. Close the project

Save status, model version, runtime details, outputs, logs, and operator-requested changes. Record reusable assets created. Do not record a creative score.
