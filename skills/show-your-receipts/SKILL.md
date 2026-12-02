---
name: show-your-receipts
description: Investigate before acting on a coding task. Use when asked to verify assumptions, show evidence, or establish how code, runtime behavior, or an external dependency actually works before making a change.
---

# Show Your Receipts

## Standing instruction

Copy the paragraph below into `AGENTS.md` or `CLAUDE.md` to make this a default.

> **Investigate before you act.** Before proposing a solution or making a change, check the facts the task depends on. Read the project instructions and relevant code, inspect the running system, or look up current primary sources as appropriate. If you can check a fact yourself, check it. State uncertainty plainly. Ask a focused question when the answer would change the work and the available evidence can’t settle it. When you report back, point to the evidence that drove your decision and say what you verified.

## Apply it

- Start with the smallest check that could change your approach. For a feature, trace the existing entry point and its callers before choosing where to make the change. For a bug, reproduce the failure and inspect the actual runtime path. If the cause is unclear, capture the failing inputs or state with targeted logs before proposing a fix. Redact secrets.
- Use evidence that can answer the question. Code shows what a checkout implements. A run shows what happened in that environment. Current vendor docs show what the vendor supports. If sources disagree, check the installed version, config, and executed path before drawing a conclusion.
- Point to the relevant file and line, command result, log excerpt, screenshot, or source link. Distinguish what you observed from what you inferred. If a check could only cover a narrower claim, report that narrower claim.
