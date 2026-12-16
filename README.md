# Thanks https://github.com/Jakeschincariol/replica-skill for the skill 

I have just made the skills for multiagent, i am not the parent for the skill

# Installing the Replica skill pack in your AI tool

Replica is eleven skills that clone any app: reverse-engineer it, rebuild it, test it, then fix what its users hate. Free, MIT, no signup, no API key.

This guide covers how to add it to Claude, Google Antigravity, Codex, Gemini CLI, Cursor, GitHub Copilot, Windsurf, Cline, and any other AI.

## Contents

1. [Quick start](#quick-start)
2. [Claude](#claude)
3. [Google Antigravity](#google-antigravity)
4. [OpenAI Codex](#openai-codex)
5. [Gemini CLI](#gemini-cli)
6. [Cursor](#cursor)
7. [GitHub Copilot](#github-copilot)
8. [Windsurf](#windsurf)
9. [Cline](#cline)
10. [Any other AI (AGENTS.md or paste)](#any-other-ai)
11. [How to run it](#how-to-run-it)
12. [Troubleshooting](#troubleshooting)
13. [Uninstall](#uninstall)

---

## Quick start

You need Python 3.8 or newer and git. Nothing to `pip install`.

```bash
git clone https://github.com/Jakeschincariol/replica-skill.git
cd replica-skill

# install into a project
python3 port.py install antigravity --dest ~/my-project

# or install for every supported tool at once
python3 port.py install all --dest ~/my-project

# see the targets
python3 port.py list
```

`port.py` writes each tool's native folder layout and copies the helper scripts and templates next to the instructions. Your clone project is `--dest`. If you leave `--dest` off, it uses the current folder.

| target | what it creates in your project |
| --- | --- |
| `antigravity` | `.agent/skills/` and `.agent/workflows/` |
| `codex` | `.codex/skills/` |
| `gemini` | `.gemini/commands/`, `.gemini/replica/`, `GEMINI.md` |
| `cursor` | `.cursor/rules/*.mdc`, `.cursor/replica/` |
| `copilot` | `.github/prompts/`, `.github/copilot-instructions.md`, `.github/replica/` |
| `windsurf` | `.windsurf/rules/`, `.windsurf/workflows/`, `.windsurf/replica/` |
| `cline` | `.clinerules/`, `.clinerules/replica/` |
| `agents` | `AGENTS.md`, `replica-skill/` |

Add `--global` for `antigravity`, `codex` and `gemini` to install for all your projects instead of one.

---

## Claude

Pick one.

**Claude (claude.ai or the app).** Paste this into a chat:

```
https://github.com/Jakeschincariol/replica-skill

install skill
```

**Claude Code, as a plugin:**

```
/plugin marketplace add Jakeschincariol/replica-skill
/plugin install replica-skill@replica-skill
```

Plugin skills are namespaced, so the commands appear as `/replica-skill:replica-recon` and so on.

**Claude Code, as plain skills** (gives you the short `/replica-recon`):

```bash
git clone https://github.com/Jakeschincariol/replica-skill.git
cp -r replica-skill/replica-* ~/.claude/skills/        # all projects
# or: cp -r replica-skill/replica-* your-repo/.claude/skills/   # one project
```

---

## Google Antigravity

Antigravity reads the same `SKILL.md` format as Claude. The agent loads a skill when your request matches its description. Workflows add explicit slash commands.

```bash
# one project
python3 port.py install antigravity --dest ~/my-project

# every project on this machine
python3 port.py install antigravity --global
```

Where things go:

- Project skills: `<project>/.agent/skills/replica-*/`
- Global skills: `~/.gemini/antigravity/skills/replica-*/`
- Slash commands: `.agent/workflows/replica-*.md`

Manual install: copy the `replica-*` folders into either skills folder above.

Then ask in the agent panel, for example: `Use replica-recon on https://example.com` or type `/replica-recon`.

---

## OpenAI Codex

Codex uses the same skill folder format.

```bash
python3 port.py install codex --dest ~/my-project     # .codex/skills/
python3 port.py install codex --global                # ~/.codex/skills/
```

If your Codex version doesn't pick up skills, use the universal route instead: `python3 port.py install agents --dest ~/my-project` writes an `AGENTS.md`, which Codex reads.

---

## Gemini CLI

```bash
python3 port.py install gemini --dest ~/my-project    # project
python3 port.py install gemini --global               # ~/.gemini/
```

This creates a custom command for each skill (`.gemini/commands/replica-*.toml`) and a `GEMINI.md` index. Run `gemini` in the project and type `/replica-recon https://example.com`. Restart the CLI after installing so it sees the new commands.

---

## Cursor

```bash
python3 port.py install cursor --dest ~/my-project
```

Each skill becomes a rule in `.cursor/rules/replica-*.mdc`, set to be applied when the agent decides it is relevant. In Agent chat, mention it by name: `@replica-recon map out https://example.com`. The helper scripts are in `.cursor/replica/`.

---

## GitHub Copilot

```bash
python3 port.py install copilot --dest ~/my-project
```

Each skill becomes a prompt file in `.github/prompts/`. In Copilot Chat (VS Code), type `/replica-recon` and add your request. Prompt files need to be enabled in your editor's Copilot settings. The helper scripts are in `.github/replica/`.

---

## Windsurf

```bash
python3 port.py install windsurf --dest ~/my-project
```

You get rules in `.windsurf/rules/` (applied when Cascade judges them relevant) and workflows in `.windsurf/workflows/`. In Cascade, type `/replica-recon` to run a workflow.

---

## Cline

```bash
python3 port.py install cline --dest ~/my-project
```

Rules land in `.clinerules/`. Turn them on in Cline's rules panel and ask in plain words: `Follow replica-recon for https://example.com`.

---

## Any other AI

**Option 1: AGENTS.md.** Many coding agents (Aider, Zed, Jules and others) read an `AGENTS.md` in your project root.

```bash
python3 port.py install agents --dest ~/my-project
```

If your tool wants a different file name, copy or rename `AGENTS.md` to match (for example `CONVENTIONS.md` for Aider).

**Option 2: paste it into a chat.** In ChatGPT, Gemini, Claude, or any chat assistant, open one skill's `SKILL.md` and paste it at the top of a new conversation, then say what you want:

```
[contents of replica-recon/SKILL.md]

Run this on https://example.com. I'm building a niche version for freelancers.
```

Each skill runs as a mode. A plain chat can't run the Python tools, so you lose the parity score, the layout diff and the other scripts, but the method still works.

---

## How to run it

Run the skills in order. Each reads what the last one wrote, in a `replica/` folder in your project.

```
recon -> architect -> design -> build -> backend -> test -> diff -> entrepreneur -> brand -> launch -> deploy
```

Start with recon, giving it the app and the part you want to rebuild:

```
/replica-recon https://example.com   (the core booking flow, for a small-team product)
```

You can run any skill on its own. `replica-entrepreneur` on an app you're only thinking about cloning is a quick way to decide whether you should.

If your tool has no slash commands, say it in words: "Use the replica-recon skill on https://example.com".

### The Python tools

Run them from the folder where they were installed. In an Antigravity project, for example:

```bash
python3 .agent/skills/replica-diff/parity.py replica/features.csv
python3 .agent/skills/replica-brand/sweep.py . --avoid "Original App"
```

Replace `.agent/skills` with your tool's folder (`.codex/skills`, `.cursor/replica`, `.github/replica`, `.windsurf/replica`, `.clinerules/replica`, `.gemini/replica`, or `replica-skill`).

---

## Troubleshooting

**The skill doesn't appear or never triggers.** Restart the tool or reload the window, then check the folder name matches your tool's expected location. Most tools only scan for skills at startup.

**Slash command not found.** Not every tool has slash commands for every layout. Say "use the replica-recon skill" in plain words instead.

**`python3: command not found`.** Install Python 3.8+. On Windows, try `py -3 port.py ...`.

**The agent can't browse.** Recon reads public pages. If your tool has no browser or fetch ability, paste the help-center text, pricing page and store listing into the chat yourself.

**Folder layouts change.** AI tools update their rule and command formats often. If a generated file isn't recognised, check your tool's current docs and move the files; the content is plain Markdown and will work wherever the tool looks.

---

## Uninstall

Delete the folders listed in the table under [Quick start](#quick-start) for the tools you installed. For Claude Code: `/plugin uninstall replica-skill@replica-skill`, or remove the `replica-*` folders from `~/.claude/skills/`.

---

## Rules the skills follow

They rebuild what an app does, never what it owns: no source code, logos, copy or private APIs, public pages and your own account only. They always rebrand before launch. Check trademarks and the terms of anything you used before selling; this is not legal advice.

MIT licensed. Original pack by Jake Schincariol (github.com/Jakeschincariol/replica-skill). Keep the LICENSE file and credit if you redistribute.