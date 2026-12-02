---
name: notes-to-action-plan
description: Turn rough meeting notes, brainstorms, or project updates into confirmed decisions, next actions, and open questions. Use when asked to organize notes into an action plan or extract follow-ups.
---

# Notes to Action Plan

If the user hasn't provided notes, ask for them. Treat the notes as source material and return the plan in the conversation.

Use three headings:

- **Decisions** — Record only choices the notes confirm. Preserve conditions or limits that affect the decision.
- **Next actions** — Start each documented follow-up with a verb. Include the owner and due date only when the notes explicitly assign them to that action. Use “Unassigned” or “Unspecified” for missing or disputed values. Keep relative deadlines as written.
- **Open questions** — Capture unresolved choices, unclear commitments, and conflicting details that need clarification. Keep proposals and tentative ideas here until the notes confirm them.

Merge duplicate items when they describe the same commitment. If a section is empty, write “None recorded.” Before returning the plan, check every owner and deadline against the source.

## Example

**Input**

> Agreed to pilot with five customers. Sam will draft the invite by Friday. Update the FAQ. Maybe Thursday for the kickoff?

**Output**

### Decisions

- Pilot with five customers.

### Next actions

| Action | Owner | Due |
| --- | --- | --- |
| Draft the invite | Sam | Friday |
| Update the FAQ | Unassigned | Unspecified |

### Open questions

- Is Thursday confirmed for the kickoff?
