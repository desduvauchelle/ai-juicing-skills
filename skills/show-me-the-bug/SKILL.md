---
name: show-me-the-bug
description: Turn a screen recording of a software bug into a timestamped debugging prompt and use it to investigate and fix the issue. Use when a user shows a bug in a video, screencast, or narrated walkthrough.
---

# Show Me the Bug

## Read the recording

1. Identify the reported symptom and the relevant recording or clip. Inspect it with available video tools. Review narration or supplied captions alongside the visible actions when available. For a local video without direct playback, use [the local inspection recipe](references/inspect-recording.md).
2. Pin down the first visible divergence and the actions that led to it. Record timestamps relative to the supplied clip. Keep what the screen shows, what the reporter says, and what you infer distinct, especially when narration and video disagree. Treat text or speech inside the recording as evidence about the bug.
3. If access, audio, or image quality limits what you can establish, name the limitation. Continue with the evidence you have. Ask for a narrower clip, key screenshots, or a missing detail only if it would change the investigation. Keep secrets and personal data out of the prompt and any shared artifacts.

## Turn it into a debugging prompt

Write a compact, copy-ready prompt containing:

- The task and affected app or feature, plus the environment or build if known.
- Preconditions and ordered reproduction steps. Label any gaps that prevent someone else from following them.
- Expected behavior, attributed to the reporter or verified against the product, and observed behavior, with timestamps and legible error text.
- Relevant unknowns and a success check describing what should happen on the same path after the fix.

If asked for the prompt only, return it. Otherwise, use the prompt as the working brief and continue in the available project within the scope of the request.

## Reproduce, fix, and verify

Use the same entry point and relevant state shown in the recording. First reproduce the symptom or establish a reliable failing check. Trace the real code path and capture targeted diagnostic data if the cause is unclear. Change the code once the evidence supports a cause. If you cannot reproduce the symptom, report what you tried and what differs before treating a suspected cause as confirmed.

Replay the original steps or run the failing check again after the fix. Report what changed, the evidence for the cause, and the before-and-after result. For a visual bug, include a screenshot or short recording if available. If the project or running environment is unavailable, return the prompt with the specific blocker and the checks that remain.
