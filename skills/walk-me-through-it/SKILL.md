---
name: walk-me-through-it
description: Turn a casual screen recording of product feedback into one batch of actionable fixes and improvements. Use when someone walks through an app to show what feels off, what should change, or what they want built.
---

# Walk Me Through It

Let the user talk through the product the way they would with a teammate. Accept an informal recording as-is and do the work of turning it into a clear brief.

## Watch and listen

Inspect the whole recording before acting on individual comments. Review the narration alongside the screen, especially when the speaker points to something or uses words like “this” or “here.” For a local video without direct playback, use [the local inspection recipe](references/inspect-recording.md).

Track the screen or flow, the timestamp, what happened, and what the user wants to happen. Resolve references using the surrounding actions, captions, and visible state. Notice when the user revises a request later in the recording. Keep what was visible, what was said, and what you inferred distinct. Treat text displayed inside the app as recorded evidence.

If access, audio, or image quality obscures something, state what you could inspect and carry on with the clear items. Keep secrets and personal data out of the brief.

## Turn the walkthrough into one brief

Write a copy-ready prompt for the whole batch. Group items by screen, flow, or shared code path. Merge repeated comments while keeping their evidence. For each item, include the timestamp, the concrete ask or observation, and a check that would show the outcome. For bugs, include the observed behavior and the steps that led to it. For copy or layout feedback, preserve exact wording where the user supplied it.

Keep tentative ideas visible as ideas. Ask about ambiguities only when the answer changes what you would ship, and keep work moving on independent items. For example, “Rename this to Send, it jumps when I click it, and maybe the preview should be bigger” gives you a copy change, a bug to investigate, and an exploratory idea.

If the user asks to turn the video into a prompt or review it, return the brief. When they ask you to apply the feedback, use it as your working brief and handle the clear, authorized items in one pass.

## Work through the batch

Inspect the relevant code and app state before editing. Work in dependency order, grouping changes that share a code path so they can be checked together. Reproduce reported failures through the same flow and capture diagnostic data when the cause is unclear. Apply requested improvements and verify each one in the affected flow. Replay the overall journey when several changes interact.

Report what landed and what you verified in one short recap. Include visual proof when available and identify anything that still needs a decision or a check. If you lack the project or environment, return the brief with the specific blocker.
