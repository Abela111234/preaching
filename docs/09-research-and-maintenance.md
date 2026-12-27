# Research and Maintenance

## 1. Purpose

Keep technical and market assumptions current without creating automatic chores or background jobs. Research is performed when the project is actively making a decision that depends on current information.

## 2. What to verify when relevant

**Open models:** Recent instruct releases, official model cards, license terms, quantized checkpoints, context behavior, memory requirements, inference compatibility, and relevant model improvements.

**Compute platforms:** Kaggle/Colab GPU access, quotas, session rules, hardware availability, and notebook limitations.

**Production software:** Blender releases/API changes, FFmpeg releases, Python compatibility, TTS models, and inference-library compatibility.

**Short-form market:** New Shorts features, distribution changes, story formats, audience trends, and emerging creator patterns worth learning from without copying their stories.

**Distribution and revenue:** Current platform features, monetization availability, licensing, and other rules only when an actual business decision depends on them.

## 3. Source hierarchy

Prefer official platform documentation, official model cards and release notes, primary research, reputable industry research with disclosed methodology, and creator/community observations as leads rather than authoritative facts.

Check the original license and model files, not just summaries.

## 4. On-demand research procedure

Refresh information before:
- Selecting or changing the main LLM.
- Installing a new inference runtime or quantization backend.
- Selecting a GPU platform.
- Selecting or replacing TTS.
- Upgrading Blender, FFmpeg, or Python dependencies.
- Making a distribution or monetization decision.
- Building a feature that depends on an external service.

For each important change, record:
- Date checked.
- Previous assumption.
- Newly verified information.
- Source URL and publication/update date where available.
- Why it matters.
- Decision taken.
- Files updated.

## 5. Avoid churn

A new model release does not automatically justify migration. A new GPU offer does not automatically make a platform better. A viral topic does not automatically fit the channel.

Change the stack only when a relevant benefit can be explained and tested. Keep a working baseline during experiments.

## 6. No automatic schedule

This project has no scheduled research workflow, automatic recurring issue creation, or background research job. Research is performed when the operator asks for it or when an active implementation decision requires current verification.
