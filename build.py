"""Convenience entry point; docs-src is the canonical documentation source."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parent / "docs-src" / "build.py"), run_name="__main__")
