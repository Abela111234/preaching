# Human Control and System Boundaries

## 1. Operator authority

The operator controls what project to make, which idea to develop, which script to use, whether to change a story or scene, whether the final video is finished, whether to publish/schedule/revise/discard it, and whether to change the creative direction.

The AI system does not make these final decisions.

## 2. No finished-video grading

Do not implement:
- Overall video scores.
- Humor, originality, pacing, or entertainment scores.
- Retention predictions presented as a verdict.
- Publishability classifiers.
- Automatic rejection or approval.
- Creative pass/fail gates.
- Systems that decide whether the operator should publish.

The model may create alternatives or make a specific revision when asked. It must not assign a quality judgement to the completed video.

## 3. Technical reporting is allowed

A technical report may say:
- Scene 04 failed to render.
- The final file is missing an audio stream.
- The export is 720 × 1280 instead of the configured 1080 × 1920.
- A narration file is missing.
- A render process exited with a non-zero code.

It must not say:
- This video is not good enough.
- The ending is weak.
- The humor is 6/10.
- This video is not publishable.

If the operator explicitly requests creative feedback in conversation, respond to that request. Do not add an unsolicited automated judge to the pipeline.

## 4. No automatic publishing

The pipeline exports a draft. Publishing and scheduling remain manual unless the operator later explicitly authorizes a particular publishing integration and action.

## 5. Transparency

Report which model/runtime was used, which stages completed, what files were generated, which stages failed, which sources informed factual details, and what assumptions were made.

Never claim a render, save, upload, or publishing action succeeded unless confirmed.

## 6. Preserve work

Save outputs between stages and keep metadata sufficient to resume after interruption. Do not overwrite completed operator-approved source files without preserving the previous version.
