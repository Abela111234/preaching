# Research and Maintenance

## 1. Purpose

Improve the studio as open models, compute platforms, software, and short-form storytelling trends change. Do not chase every release. Update the project when a change is relevant and backed by evidence.

## 2. Monitor

**Open models:** New instruct releases, model-card changes, license changes, quantized releases, context and structured-output support, memory needs, inference compatibility, creative-writing and coding benchmarks.

**Compute:** Kaggle GPU allocation and session rules, Colab limits/hardware, notebook terms affecting model inference and rendering, and genuinely free compute alternatives.

**Production software:** Blender releases/API changes, FFmpeg releases/security changes, Python compatibility, TTS releases, and inference-library updates.

**Short-form market:** Shorts features, storytelling patterns, platform distribution changes, recurring audience interests, and competitor formats worth learning from without copying their plots.

**Distribution and revenue:** Current platform features, monetization eligibility in the operator's country, revenue-share changes, licensing requirements, and other rules only when they affect an actual decision.

## 3. Source hierarchy

Prefer:
1. Official platform documentation and release notes.
2. Official model cards and organization announcements.
3. Primary research papers and benchmark methods.
4. Reputable industry research with a disclosed sample and date.
5. Creator observations and community discussions as leads, not authoritative facts.

Inspect model-card license fields and actual files rather than relying on third-party summaries.

## 4. Weekly refresh routine

A scheduled GitHub Actions workflow opens a weekly research-review issue. During the review:
1. Check the current date.
2. Review recent open-weight model releases and candidate changes.
3. Check Kaggle and Colab documentation.
4. Check Blender, FFmpeg, Python, and TTS releases.
5. Review current short-form storytelling and creator-format developments.
6. Recheck distribution or monetization facts only where a project decision depends on them.
7. Update only claims that changed or became better supported.
8. Add source links and retrieval dates.
9. Update CURRENT_STATE.md if a decision or next action changes.
10. Add a CHANGELOG.md entry.
11. Close the issue after the documentation update is committed.

The workflow is a reminder, not an autonomous research agent. A person or assistant must perform the review and commit evidence-based updates.

## 5. Refresh on demand

Refresh before choosing/changing the main LLM, inference runtime, GPU platform, TTS model, Blender/FFmpeg/Python dependency, or a distribution/monetization strategy.

## 6. Evidence log

For each change record date checked, topic, previous assumption, new verified information, source URL, project relevance, decision taken, and files updated.

Do not store unsupported claims as facts.

## 7. Avoid churn

A new model release does not automatically justify migration. A new GPU offer does not automatically make a platform better. A viral niche does not automatically fit the channel.

Change the stack only when a relevant benefit can be tested. Keep a working baseline during experiments.

## 8. Scheduled workflow caveat

GitHub scheduled workflows are best-effort and may be delayed. In public repositories, GitHub automatically disables scheduled workflows after 60 days without repository activity. The workflow can also be run manually through workflow_dispatch. If the Actions workflow is disabled, re-enable it in the repository's Actions tab. See the official documentation: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows

The weekly issue is not the only maintenance mechanism. Check this document whenever a long-paused project is resumed.
