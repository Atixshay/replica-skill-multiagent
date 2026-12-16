#!/usr/bin/env python3
"""Port the Replica skill pack to other AI coding agents.

Usage:
    python3 port.py list
    python3 port.py install <target> [--dest DIR] [--global]
    python3 port.py install all --dest ~/my-project

Targets:
    antigravity   .agent/skills/<name>/ (+ .agent/workflows/<name>.md for slash commands)
    codex         .codex/skills/<name>/ (Codex skills, same SKILL.md format)
    gemini        .gemini/commands/<name>.toml + GEMINI.md index (Gemini CLI)
    cursor        .cursor/rules/<name>.mdc
    copilot       .github/prompts/<name>.prompt.md + .github/copilot-instructions.md
    windsurf      .windsurf/rules/<name>.md + .windsurf/workflows/<name>.md
    cline         .clinerules/<name>.md
    agents        AGENTS.md (universal: Codex, Aider, Zed, Jules, and others)

Skill folders (scripts, templates) are copied next to the instructions, so
relative paths like `python3 replica-diff/parity.py` keep working.
Standard library only. MIT, derived from Jakeschincariol/replica-skill.
"""
import argparse, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS = sorted(p for p in ROOT.glob("replica-*") if (p / "SKILL.md").exists())
FM = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.S)
CREDIT = "<!-- Derived from github.com/Jakeschincariol/replica-skill (MIT) -->\n"


def parse(skill: Path):
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    m = FM.match(text)
    if not m:
        sys.exit(f"{skill.name}: SKILL.md has no frontmatter")
    head, body = m.groups()
    name = re.search(r"^name:\s*(.+)$", head, re.M).group(1).strip()
    d = re.search(r"^description:\s*(>-?|\|-?)?\s*(.*?)(?=^\w+:|\Z)", head, re.M | re.S)
    desc = " ".join(d.group(2).split()).strip("'\"")
    return name, desc, body.strip()


def neutral(body: str, tool: str, skills_dir: str) -> str:
    """Remove Claude-only wording; point at the target tool's folders."""
    body = body.replace(".claude/skills/", skills_dir + "/")
    body = re.sub(r"\bClaude Code\b", tool, body)
    body = re.sub(r"\bClaude\b", "the agent", body)
    return body


def q(s: str) -> str:  # YAML single-quote
    return "'" + s.replace("'", "''") + "'"


def copy_folder(src: Path, dst: Path):
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("  wrote", path)


def antigravity(dest, glob):
    base = (Path.home() / ".gemini/antigravity") if glob else dest / ".agent"
    root = base / "skills"
    shown = "~/.gemini/antigravity/skills" if glob else ".agent/skills"
    for s in SKILLS:
        copy_folder(s, root / s.name)
        f = root / s.name / "SKILL.md"
        m = FM.match(f.read_text(encoding="utf-8"))
        f.write_text(f"---\n{m.group(1)}\n---\n{CREDIT}{neutral(m.group(2), 'Antigravity', shown)}\n", encoding="utf-8")
        print("  skill ", root / s.name)
    # Workflows give the /replica-* slash commands (skills alone are agent-triggered)
    wf = base / "workflows"
    for s in SKILLS:
        name, desc, _ = parse(s)
        write(wf / f"{name}.md",
              f"---\ndescription: {q(desc[:240])}\n---\n{CREDIT}"
              f"Read and follow `{shown}/{s.name}/SKILL.md` in full, using the scripts and templates "
              f"in that folder. Write output to the project's `replica/` folder.\n")


def codex(dest, glob):
    base = (Path.home() / ".codex") if glob else dest / ".codex"
    root = base / "skills"
    for s in SKILLS:
        copy_folder(s, root / s.name)
        f = root / s.name / "SKILL.md"
        m = FM.match(f.read_text(encoding="utf-8"))
        f.write_text(f"---\n{m.group(1)}\n---\n{CREDIT}{neutral(m.group(2), 'Codex', '~/.codex/skills' if glob else '.codex/skills')}\n", encoding="utf-8")
        print("  skill ", root / s.name)


def gemini(dest, glob):
    base = (Path.home() / ".gemini") if glob else dest / ".gemini"
    for s in SKILLS:
        name, desc, body = parse(s)
        copy_folder(s, base / "replica" / s.name)
        prompt = neutral(body, "Gemini CLI", ('~/.gemini' if glob else '.gemini') + '/replica')
        esc = lambda t: t.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
        write(base / "commands" / f"{name}.toml",
              'description = "' + desc[:200].replace("\\", "\\\\").replace('"', "'") + '"\n'
              'prompt = """\n' + esc(prompt) + '\n\nUser request: {{args}}\n"""\n')
    idx = "\n".join(f"- /{parse(s)[0]}: {parse(s)[1][:140]}" for s in SKILLS)
    write(dest / "GEMINI.md" if not glob else base / "GEMINI.md",
          f"# Replica skill pack\nSlash commands, run in order: recon, architect, design, build, backend, test, diff, entrepreneur, brand, launch, deploy.\nOutput lives in `replica/`.\n\n{idx}\n")


def cursor(dest, glob):
    for s in SKILLS:
        name, desc, body = parse(s)
        copy_folder(s, dest / ".cursor/replica" / s.name)
        write(dest / ".cursor/rules" / f"{name}.mdc",
              f"---\ndescription: {q(desc)}\nglobs:\nalwaysApply: false\n---\n{CREDIT}"
              f"Helper files for this rule are in `.cursor/replica/{name}/`.\n\n"
              f"{neutral(body, 'Cursor', '.cursor/replica')}\n")


def copilot(dest, glob):
    for s in SKILLS:
        name, desc, body = parse(s)
        copy_folder(s, dest / ".github/replica" / s.name)
        write(dest / ".github/prompts" / f"{name}.prompt.md",
              f"---\nmode: agent\ndescription: {q(desc[:240])}\n---\n{CREDIT}"
              f"Helper files are in `.github/replica/{name}/`.\n\n{neutral(body, 'Copilot', '.github/replica')}\n")
    idx = "\n".join(f"- `/{parse(s)[0]}`: {parse(s)[1][:140]}" for s in SKILLS)
    write(dest / ".github/copilot-instructions.md",
          f"# Replica prompts\nUse the prompt files in `.github/prompts/`, in order.\n\n{idx}\n")


def windsurf(dest, glob):
    for s in SKILLS:
        name, desc, body = parse(s)
        copy_folder(s, dest / ".windsurf/replica" / s.name)
        text = neutral(body, "Windsurf", ".windsurf/replica")
        write(dest / ".windsurf/rules" / f"{name}.md",
              f"---\ntrigger: model_decision\ndescription: {q(desc[:240])}\n---\n{CREDIT}{text}\n")
        write(dest / ".windsurf/workflows" / f"{name}.md",
              f"---\ndescription: {q(desc[:240])}\n---\n{CREDIT}{text}\n")


def cline(dest, glob):
    for s in SKILLS:
        name, desc, body = parse(s)
        copy_folder(s, dest / ".clinerules/replica" / s.name)
        write(dest / ".clinerules" / f"{name}.md",
              f"{CREDIT}# {name}\n\nWhen: {desc}\n\n{neutral(body, 'Cline', '.clinerules/replica')}\n")


def agents(dest, glob):
    out = [CREDIT, "# Replica: clone-any-app workflow\n",
           "Run in order: recon, architect, design, build, backend, test, diff, entrepreneur, brand, launch, deploy.",
           "Each step reads what the last wrote in `replica/`. Helper scripts are in `replica-skill/<name>/`.\n"]
    for s in SKILLS:
        name, desc, body = parse(s)
        copy_folder(s, dest / "replica-skill" / s.name)
        out.append(f"\n---\n\n## {name}\n\n**Use when:** {desc}\n\n"
                   + re.sub(r"^# ", "### ", neutral(body, "the agent", "replica-skill"), flags=re.M))
    write(dest / "AGENTS.md", "\n".join(out) + "\n")


TARGETS = dict(antigravity=antigravity, codex=codex, gemini=gemini, cursor=cursor,
               copilot=copilot, windsurf=windsurf, cline=cline, agents=agents)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["list", "install"])
    ap.add_argument("target", nargs="?", choices=[*TARGETS, "all"])
    ap.add_argument("--dest", default=".", help="project folder (default: current)")
    ap.add_argument("--global", dest="glob", action="store_true",
                    help="install to the tool's user-level folder where supported (antigravity, codex, gemini)")
    a = ap.parse_args()
    if a.cmd == "list":
        print("\n".join(TARGETS)); return
    if not a.target:
        ap.error("install needs a target")
    dest = Path(a.dest).expanduser().resolve()
    for t in (TARGETS if a.target == "all" else [a.target]):
        print(f"[{t}]")
        TARGETS[t](dest, a.glob)
    print("\nDone. Python tools need 3.8+, no pip installs.")


if __name__ == "__main__":
    main()
