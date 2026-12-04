#!/usr/bin/env python3
"""Install only the bundled skill, preserving the previous skill in a dated backup."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import shutil
import sys
import tempfile


def install_skill(source: Path, profile_home: Path) -> dict[str, str | None]:
    source = source.expanduser().resolve()
    profile_home = profile_home.expanduser().resolve()
    if not (source / "SKILL.md").is_file():
        raise ValueError(f"Bundled skill is missing: {source / 'SKILL.md'}")
    skills_directory = profile_home / "skills"
    target = skills_directory / "bali-reset"
    if source == target or source in target.parents or target in source.parents:
        raise ValueError("The bundled source and installation target must be separate directories")
    skills_directory.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".bali-reset-install-", dir=skills_directory))
    backup = None
    try:
        shutil.copytree(source, staging, dirs_exist_ok=True, symlinks=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
        if target.exists() or target.is_symlink():
            backup_directory = profile_home / "skill-backups"
            backup_directory.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
            backup = backup_directory / f"bali-reset-{stamp}"
            target.rename(backup)
        try:
            staging.rename(target)
        except OSError:
            if backup is not None and not target.exists() and not target.is_symlink():
                backup.rename(target)
            raise
    finally:
        if staging.exists():
            shutil.rmtree(staging)
    return {"installed": str(target), "backup": str(backup) if backup is not None else None}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install Bali Reset into a Hermes profile, backing up any previous version. No MCP configuration is changed.")
    parser.add_argument("--home", type=Path, default=Path(os.environ.get("HERMES_HOME") or Path.home() / ".hermes"), help="Hermes profile directory (default: HERMES_HOME or ~/.hermes)")
    args = parser.parse_args(argv)
    source = Path(__file__).resolve().parent / "skill" / "bali-reset"
    try:
        receipt = install_skill(source, args.home)
    except (OSError, ValueError) as exc:
        print(f"Installation failed: {exc}", file=sys.stderr)
        return 1
    print(f"Installed Bali Reset: {receipt['installed']}")
    if receipt["backup"]:
        print(f"Previous version preserved: {receipt['backup']}")
    print("Open a fresh Hermes session and run /bali-reset.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
