#!/usr/bin/env python3
"""Install the local skill into a chosen project; never overwrite existing files."""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIRS = {"codex": ".agents/skills", "claude": ".claude/skills", "cursor": ".cursor/skills"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=DIRS, required=True)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    if not project.is_dir():
        parser.error("Project directory does not exist")
    source = ROOT / "paper-reading"
    if not (source / "SKILL.md").is_file():
        parser.error("Source SKILL.md is missing")
    dest = project / DIRS[args.agent] / "paper-reading"
    if not dest.resolve().is_relative_to(project):
        parser.error("Destination resolves outside project")
    if dest.exists() or dest.is_symlink():
        parser.error(f"Skill already exists: {dest}. Back it up and move it before reinstalling.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, dest)
    print(f"Installed: {dest}")
    print("Open a new agent session and ask to use paper-reading.")


if __name__ == "__main__":
    main()
