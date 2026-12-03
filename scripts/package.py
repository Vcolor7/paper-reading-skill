#!/usr/bin/env python3
"""Build/check the public Skill ZIP using Python 3.9+ standard library."""
import argparse
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_STORED

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "paper-reading"
ARCHIVE = ROOT / "downloads" / "paper-reading.zip"


def source_files():
    source = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    parts = source.split("---", 2)
    if len(parts) != 3 or parts[0].strip():
        raise ValueError("Missing YAML frontmatter")
    header = parts[1]
    if not re.search(r"^name: paper-reading\s*$", header, re.M):
        raise ValueError("Skill name mismatch")
    match = re.search(r"^description: >-\s*\n((?:  [^\n]+\n)+)", header, re.M)
    if not match or not 0 < len(" ".join(match[1].split())) <= 1024:
        raise ValueError("Invalid folded description")
    if not re.search(r'^  version: "[0-9]+\.[0-9]+\.[0-9]+"$', header, re.M):
        raise ValueError("Missing semantic version")
    for ref in re.findall(r"\]\((references/[^)]+)\)", parts[2]):
        target = (SKILL / ref).resolve()
        if not target.is_relative_to(SKILL / "references") or not target.is_file():
            raise ValueError(f"Broken reference: {ref}")
    paths = [SKILL / "SKILL.md", SKILL / "LICENSE", *sorted((SKILL / "references").glob("*.md"))]
    if len(paths) < 3:
        raise ValueError("Missing reference files")
    if any(p.is_symlink() for p in paths):
        raise ValueError("Symlinks are not allowed in distributable")
    return {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in sorted(paths)}


def check(files):
    with ZipFile(ARCHIVE) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or set(names) != set(files):
            raise ValueError("Archive contains unexpected or missing paths")
        if z.testzip() is not None:
            raise ValueError("ZIP CRC check failed")
        for name, data in files.items():
            if z.read(name) != data:
                raise ValueError(f"Stale archive: {name}; regenerate with scripts/package.py")
    print(f"Validated {len(files)} files: {ARCHIVE}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = source_files()
    if not args.check:
        ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(ARCHIVE, "w") as z:
            for name, data in files.items():
                info = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                info.compress_type = ZIP_STORED
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, data)
    check(files)


if __name__ == "__main__":
    main()
