#!/usr/bin/env python3
"""Launch the bundled stdio MCP server without printing protocol-breaking output."""
from pathlib import Path
import runpy
import sys

SCRIPTS = Path(__file__).resolve().parent / "skill" / "bali-reset" / "scripts"
sys.path.insert(0, str(SCRIPTS))

if __name__ == "__main__":
    runpy.run_path(str(SCRIPTS / "server.py"), run_name="__main__")
