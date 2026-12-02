# AI Juicing Skills

Small, reusable workflows for AI assistants. Each skill lives in its own folder under `skills/` and starts with a `SKILL.md`.

| Skill | What it does | Download |
| --- | --- | --- |
| [Notes to Action Plan](skills/notes-to-action-plan/SKILL.md) | Organizes rough notes into decisions, next actions, and questions. Keeps missing owners and dates explicit. | [Single-skill ZIP](dist/notes-to-action-plan.zip) |

[Download all skills](dist/ai-juicing-skills-all.zip). The collection currently contains one skill.

## Select one or install all

- **Select one** — Use its individual ZIP for a supported upload, or extract the ZIP to get its named skill folder.
- **Install all** — Extract the collection ZIP. For local agents, copy each named folder inside the extracted `skills/` directory to the destination below. For upload-based installs, use each skill’s individual ZIP in turn. The collection ZIP is for extraction.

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

Open the skill’s `SKILL.md`. Paste the Markdown after its YAML header into your agent’s chat, then add your notes and ask it to apply those instructions.

## Rebuild the ZIPs

From the repository root, run `python3 scripts/package.py`. The script uses the Python standard library and writes the downloads to `dist/`. The skills themselves are instructions only.

Installation guidance checked 2026-12-01. The vendor pages above are living documentation. [Agent Skills specification](https://agentskills.io/specification) · [Pinned specification revision](https://github.com/agentskills/agentskills/blob/217be548739f21d6008915c29aefe320ea1a90af/docs/specification.mdx)
