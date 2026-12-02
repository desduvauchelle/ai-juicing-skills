---
name: thread-card
description: Close a coding work thread with a short Markdown card showing the status, the ask, and proof. Use when asked for a thread card or a verified wrap-up of completed or blocked work.
---

# Thread Card

## Standing instruction

Copy the paragraph below into `AGENTS.md` or `CLAUDE.md` to make this a default.

> **End work threads with a Thread Card.** For a feature, bug fix, or improvement, end the final reply with a short Markdown card containing STATUS, ASK, and PROOF, in that order. State the ask in one line. Verify the outcome yourself and show the result. Use an embedded screenshot or recording for a visual change. For other changes, say what you exercised and what happened. Give each fact one place and keep file inventories and git state out of the card. Add YOU CHECK, DECIDE, or NEXT only when one applies. Skip the card for questions, explanations, lookups, and chat where nothing was changed.

## Write the card

Use this layout at the very end of the final reply. Replace the sample lines with the actual request and evidence.

```markdown
---
**STATUS: DONE**

**ASK**
- Keep a draft when saving fails.

**PROOF**
- Forced a save failure, retried, and confirmed the original draft was still editable and saved on retry.
```

- Choose **DONE** after verifying the requested outcome. Use **BLOCKED** when work cannot proceed, **DECISION NEEDED** for a consequential choice, **NEEDS YOUR CHECK** when verification genuinely requires the user, or **RESEARCH ONLY** for a work thread that ended at research.
- In **PROOF**, describe the actual interaction and result. Include what remains unverified when it matters. Test counts can support the result. For visual proof, embed the artifact with Markdown, for example `![Result](</absolute/path to screenshot.png>)`.
- Append optional fields in this order. **YOU CHECK** gives one action and what success looks like and is required for **NEEDS YOUR CHECK**. **DECIDE** states the choice that changes or blocks the work. **NEXT** is for meaningful follow-up beyond the current ask.
