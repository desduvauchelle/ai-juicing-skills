---
name: fail-loud
description: Make failures and fallbacks visible in the product and its logs. Use when a failed request appears to succeed, an app silently switches providers or returns cached data, or an API error is too vague to act on.
---

# Fail Loud

## Standing instruction

> **Make failures and fallbacks visible.** When a request fails or the app falls back, log what failed and which path actually ran. Surface a fallback where the user sees the first affected result, and say what changed. If the operation fails outright, say what failed and give a recovery action when one exists. Verify the normal and failure paths before calling it fixed.

## Trace what actually happened

Start with errors, timeouts, validation responses, and fallback events. Follow one request from its entry point to the result shown to the user. Check which service, provider, cache, or default produced the result. If the path is unclear, add targeted instrumentation to the decision point and reproduce the behavior before changing it.

## Make each outcome clear

- **Failure.** Return and display a failure state that matches what happened. Give actionable validation feedback, including the failed field or rule when appropriate. For unexpected rejections between services you own, check the actual request against the server contract, fix proven mismatches, and pin the agreed shape with a contract test. Keep expected user-input and permission errors actionable.
- **Fallback.** Preserve intended recovery and log a named event with the primary path, reason or status, the alternate path, and its outcome. Surface the alternate path at the first affected result and explain any impact on what the user can rely on, such as model capability or data freshness. Reuse that status for repeated failures within the same degraded period.
- **Diagnostics.** Keep credentials and sensitive payloads out of routine logs. Use a request or correlation ID when available so the user-facing result can be matched to the relevant event.

## Prove both paths

Exercise a successful request and force the relevant failure in a controlled environment. Verify which path ran, what the user saw, and what was logged. If a fallback is supported, check both that it produces the intended degraded result and that its own failure is surfaced. Report which path each check exercised and flag any path you could not verify.
