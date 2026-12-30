"""Reject generated updates to the editorial profile."""
from pathlib import Path

if "<!-- RECENT:" in Path("README.md").read_text():
    raise ValueError("Recent activity is retired. Review project links manually.")
