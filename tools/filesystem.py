from pathlib import Path

from tools.registry import tool


@tool
def read_file(path: str):
    """Read a text file."""

    return Path(path).read_text(encoding="utf-8")