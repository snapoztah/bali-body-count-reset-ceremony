#!/usr/bin/env python3
"""Convenient package entry point for the bundled Bali Reset CLI."""
from pathlib import Path
import runpy
import sys

SCRIPTS = Path(__file__).resolve().parent / "skill" / "bali-reset" / "scripts"
sys.path.insert(0, str(SCRIPTS))

if __name__ == "__main__":
    runpy.run_path(str(SCRIPTS / "cli.py"), run_name="__main__")
