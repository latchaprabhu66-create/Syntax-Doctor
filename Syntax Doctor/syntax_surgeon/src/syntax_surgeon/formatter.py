"""Code formatting helpers."""

import black
import autopep8


def format_code(source: str) -> str:
    # first run black, then autopep8 for additional tweaks
    fixed = black.format_str(source, mode=black.Mode())
    fixed = autopep8.fix_code(fixed)
    return fixed
