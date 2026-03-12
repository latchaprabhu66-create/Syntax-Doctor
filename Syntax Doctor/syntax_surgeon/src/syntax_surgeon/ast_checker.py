"""Utility for checking Python syntax using the AST module."""

import ast


def is_valid(source: str) -> bool:
    try:
        ast.parse(source)
        return True
    except SyntaxError:
        return False
