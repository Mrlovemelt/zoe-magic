#!/usr/bin/env python3
"""Install either Zoe Magic skill pack, or both, from this checkout."""

import argparse
import os
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parents[1]
PACKS = ("workflow", "zoe")


def install(pack, destination):
    selected = PACKS if pack == "all" else (pack,)
    sources = []
    for name in selected:
        skills = sorted(path.parent for path in (ROOT / name / "skills").glob("*/SKILL.md"))
        if not skills:
            raise ValueError(f"Missing skills for the {name} pack. Run this tool from a full checkout.")
        sources.extend(skills)

    conflicts = [
        source.name
        for source in sources
        if (destination / source.name).exists() or (destination / source.name).is_symlink()
    ]
    if conflicts:
        raise ValueError(f"Existing skill folders in {destination}: {', '.join(conflicts)}")

    destination.mkdir(parents=True, exist_ok=True)
    installed = []
    try:
        for source in sources:
            target = destination / source.name
            target.mkdir()
            installed.append(target)
            shutil.copytree(source, target, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".DS_Store"))
    except (OSError, KeyboardInterrupt):
        for target in reversed(installed):
            shutil.rmtree(target)
        raise

    return installed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pack", choices=("all", *PACKS), default="all", nargs="?")
    codex_directory = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    parser.add_argument("--dest", type=Path, default=codex_directory / "skills", help="destination skills directory")
    args = parser.parse_args()
    try:
        installed = install(args.pack, args.dest.expanduser())
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    for path in installed:
        print(f"Installed {path}")


if __name__ == "__main__":
    main()
