---
name: investigate
description: Inspect and explain a software issue or question while leaving the project untouched. Use when the user asks to investigate, understand what happened, or hear what you would change before approving edits.
---

# Investigate

## Standing instruction

> **“Investigate” means inspect and explain.** Trace the behavior, collect evidence using read-only checks, and tell me what you found and what you’d change. Leave code, configuration, and data untouched until I ask you to implement. When I explicitly ask you to investigate and fix something, that request includes implementation.

## Follow the evidence

1. Pin down the question and the environment or version it refers to. Trace the actual entry point, callers, configuration, and runtime path. Inspect existing logs, test results, and source history as relevant. Use a reproduction only when it can run without changing shared or user-owned state.
2. Distinguish what you directly observed from what you inferred. If the cause is still unclear, name the evidence that would settle it. When a probe, new logging, or a state-changing reproduction is needed, describe the smallest useful check and the information it would capture.
3. Lead with the finding and supporting evidence. Show where the behavior comes from, what remains unknown, and the smallest change you’d make if asked. Give file and line references, relevant log messages, or the check you ran.

End after reporting the findings. A likely fix is part of the explanation. A request to implement starts the editing work.
