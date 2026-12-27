# Visual and Animation Bible

## 1. Visual objective

The animation should be clear, expressive, efficient to produce, and recognizable across episodes. It does not need to be photorealistic. It must make the action readable on a phone and provide interesting visual movement while narration moves the story forward.

The initial recommendation is 2D vector or lightweight 2.5D motion graphics. They are easier to systematize than full 3D while supporting expressive staging. Test before committing to a large Blender pipeline.

## 2. No generative visual assets

Do not use text-to-image, image-to-image, text-to-video, or image-to-video generation.

Create visuals with:
- Original vector illustrations.
- Procedural geometry.
- Programmatically assembled 2D assets.
- Reusable character rigs.
- Blender meshes, materials, lighting, and camera work.
- Code-driven motion graphics.
- Conventional compositing.

The LLM may produce asset descriptions, scene plans, SVG source, Python scripts, Blender Python, and animation parameters. These are instructions and code, not generated visual media.

## 3. Vertical-first composition

Initial canvas: 9:16, 1080 × 1920, 24 fps for the first resource-conscious pilot. Test 30 fps after reviewing the first draft if faster motion materially benefits the story.

Keep essential subjects and text inside a central safe area so platform interface elements do not obscure them.

Use one dominant readable action per shot, clear silhouettes, large objects, strong foreground/background separation, and limited on-screen text.

## 4. Shot specification

Each shot defines:
- Shot ID and timing.
- Location/background.
- Characters and props.
- Character positions and orientation.
- Action and expression.
- Camera framing and movement.
- Visual transition.
- Narration line or cue.
- Sound cue.
- Required assets.
- Continuity note.

Avoid static images when the narration explains a complex event. Use motion, a diagram, a comparison, or a change in composition to carry the explanation.

## 5. Reusable character system

Build a small library instead of making every character from scratch.

A character definition includes stable ID, proportions, views, palette, clothing, expression set, rig controls, movement set, and file conventions.

Potential reusable actions: idle, walk, run, look, point, hold, pick up, drop, react, celebrate, panic, fall, turn, sit, and stand.

Do not force one mascot into every episode when a different protagonist better serves the story.

## 6. Asset library

Suggested folders:
- characters/
- props/
- environments/
- backgrounds/
- typography/
- effects/
- rigs/
- materials/
- sound/

Each asset needs a manifest entry describing its ID, path, format, dependencies, license/provenance, and allowed reuse.

## 7. Motion grammar

Use motion to communicate cause and effect:
- Push in to reveal a detail.
- Pull back to reveal scale.
- Match cut between related shapes.
- Track an object.
- Freeze briefly before a reveal.
- Cut faster during escalation.
- Hold long enough for a visual joke to land.
- Use split-screen comparisons.
- Transition from a diagram into the fictional world.

Avoid transitions that add no storytelling value.

## 8. Tool choice

Use the simplest reliable tool for each shot:
- SVG/Python for crisp 2D and procedural graphics.
- HTML/CSS/SVG animation for typography and diagrams if rendering is reliable.
- Blender for rigging, 3D staging, lighting, cameras, and procedural environments.
- FFmpeg for composition, captions, audio, and final encoding.

Do not force every video into Blender. Full 3D is justified only when it materially improves the story.

## 9. Structured scene data

Storyboard data should be structured before rendering. The renderer must consume stable scene fields, not infer timing, asset IDs, or character identity from free-form prose.

Save scene JSON, SVG, Blender Python, keyframe specifications, asset manifests, and subtitle timing as editable source files.

## 10. Continuity

Maintain consistent character proportions and appearance within an episode, consistent prop identity, comprehensible spatial direction, and visible cause-and-effect actions. No unexplained object teleportation or character changes.

## 11. Render target

Initial delivery target:
- MP4.
- H.264 video.
- AAC audio.
- 1080 × 1920.
- 24 fps for the first pilot; test 30 fps after reviewing the first draft.
- Intelligible narration.
- Captions burned in or supplied separately according to distribution needs.

Verify platform and encoder requirements before changing this profile.

## 12. No automated creative judgement

The system can confirm render completion, file presence, and technical metadata. It must not rate the creative quality of the animation. The operator watches the draft and decides.
