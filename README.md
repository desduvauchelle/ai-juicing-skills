# AI Juicing Skills

Reusable workflows for AI coding assistants, from investigating a change to showing that it works.

## Install with the Skills CLI

Run one of these commands from your project. The installer lets you choose your agent and installs the skills in the current project by default. Add `--global` to install for your user across projects. [Skills CLI documentation](https://github.com/vercel-labs/skills)

```sh
# Choose which skills to install
npx skills@latest add desduvauchelle/ai-juicing-skills

# Install a single skill by name
npx skills@latest add desduvauchelle/ai-juicing-skills --skill walk-me-through-it

# Install every skill for the agents you choose
npx skills@latest add desduvauchelle/ai-juicing-skills --skill '*'
```

## Browse and download

| Skill | What it does | Download |
| --- | --- | --- |
| [Show Your Receipts](skills/show-your-receipts/SKILL.md) | Investigate before acting. Check code, runtime behavior, or current sources and show what drove the decision. | [Single-skill ZIP](dist/show-your-receipts.zip) |
| [Investigate](skills/investigate/SKILL.md) | Trace and explain a problem, then describe what you would change while leaving the project untouched. | [Single-skill ZIP](dist/investigate.zip) |
| [Fail Loud](skills/fail-loud/SKILL.md) | Make failures and degraded results visible to users, and verify which path actually ran. | [Single-skill ZIP](dist/fail-loud.zip) |
| [Thread Card](skills/thread-card/SKILL.md) | Close a work thread with a five-second read of the ask, status, and proof. | [Single-skill ZIP](dist/thread-card.zip) |
| [Walk Me Through It](skills/walk-me-through-it/SKILL.md) | Talk through your app like you would with a teammate. The agent turns the recording into one brief and can work through the fixes and improvements as a batch. | [Single-skill ZIP](dist/walk-me-through-it.zip) |
| [Accessibility Scan](skills/accessibility-scan/SKILL.md) | Scan every page template and UI state of your site in a real browser with axe, fix the shared cause, and rescan to show the before and after. | [Single-skill ZIP](dist/accessibility-scan.zip) |
| [Accessibility Keyboard](skills/accessibility-keyboard/SKILL.md) | Prove the whole site works from the keyboard alone by pressing real keys: focus order, visible focus, traps, and dialogs. | [Single-skill ZIP](dist/accessibility-keyboard.zip) |
| [Notes to Action Plan](skills/notes-to-action-plan/SKILL.md) | Organizes rough notes into decisions, next actions, and questions. Keeps missing owners and dates explicit. | [Single-skill ZIP](dist/notes-to-action-plan.zip) |

[Download all skills as a ZIP](dist/ai-juicing-skills-all.zip). Extract it to get every skill folder under `skills/`. For agents that accept uploads, use the individual ZIPs.

To use a skill as a standing rule, copy its standing instruction into your `AGENTS.md` or `CLAUDE.md`. [Show Your Receipts](skills/show-your-receipts/SKILL.md#standing-instruction) sets an evidence standard for changes. [Investigate](skills/investigate/SKILL.md#standing-instruction) gives you a way to ask for findings before deciding whether to edit. [Fail Loud](skills/fail-loud/SKILL.md#standing-instruction) and [Thread Card](skills/thread-card/SKILL.md#standing-instruction) also have standing instructions.

For Walk Me Through It, attach a recording or give the agent its local path and say what you’d like it to do with your feedback.

## Install by platform

### Claude (web or desktop)

Open **Customize → Skills → + → Create skill → Upload a skill**. Select the individual ZIP and check that the skill is enabled. The ZIP opens to the named skill folder with `SKILL.md` inside.

Claude documents skills for Free, Pro, Max, Ultra, Team, and Enterprise with code execution and file creation enabled. On individual plans, check **Settings → Capabilities**. On Team or Enterprise, an organization owner can check **Organization settings → Plugins & skills → Policy** for code execution and skills. If upload is unavailable, the owner can also check **User-created skills** or the Enterprise role’s **Create skills** permission. [Using skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Custom skill ZIP structure](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

### ChatGPT workspace Skills

In an eligible workspace, open **Plugins → Skills → Add → Upload from your computer** and try the individual ZIP. If the uploader rejects the layout, use **Create with editor** to recreate the skill from its `SKILL.md`, if available. OpenAI Support recommends an individual skill ZIP, and the Help Center leaves the archive layout unspecified.

OpenAI lists eligible Business, Enterprise, Healthcare, and Edu workspaces, subject to rollout and settings. If uploading is missing in Enterprise or Edu, ask an admin to check **Permissions & roles → Enable skills / Enable skill uploading** for your role. Otherwise use the Markdown fallback below. [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [OpenAI Support ZIP guidance](https://community.openai.com/t/codex-created-a-skill-can-i-get-chatgpt-to-use-it/1408796/8)

### Codex and Claude Code (local)

Extract either ZIP and copy the whole named skill folder, including `SKILL.md`, into the scope you want. The first path is relative to the target project root.

| Agent | This project | Your local user | Example invocation |
| --- | --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` | `$notes-to-action-plan` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/notes-to-action-plan` |

For example, a Codex project install ends at `.agents/skills/notes-to-action-plan/SKILL.md`. Then ask the agent to turn your notes into an action plan. Start a fresh session if the skill does not appear. Local file copies are separate from ChatGPT workspace Skills. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [OpenAI skill controls](https://learn.chatgpt.com/docs/enterprise/skills)

### Plain Markdown fallback

Open the skill’s `SKILL.md`. Paste the Markdown after its YAML header into your agent’s chat, share any referenced file the workflow needs, and ask the agent to apply the instructions.

## Maintain the catalog

Put each skill in its own `skills/<name>/` folder with a `SKILL.md` whose frontmatter `name` matches the folder name. Add it to the catalog above and run `python3 scripts/package.py` from the repository root to rebuild the individual and collection ZIPs in `dist/`. Commit the updated ZIPs alongside their sources so GitHub readers can download them directly.

Platform-specific upload and manual installation guidance checked 2026-12-01. [Agent Skills specification](https://agentskills.io/specification) · [Pinned specification revision](https://github.com/agentskills/agentskills/blob/217be548739f21d6008915c29aefe320ea1a90af/docs/specification.mdx)
