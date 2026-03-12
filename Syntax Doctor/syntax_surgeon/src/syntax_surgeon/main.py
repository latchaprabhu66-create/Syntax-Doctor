"""Entry point for the Syntax Surgeon CLI or application."""

import argparse
from . import ast_checker, formatter, conversation


def main():
    parser = argparse.ArgumentParser(description="Syntax Surgeon code assistant")
    parser.add_argument("path", help="Path to Python file to analyze")
    args = parser.parse_args()

    code = open(args.path).read()
    if ast_checker.is_valid(code):
        fixed = formatter.format_code(code)
        print(f"Formatted code:\n{fixed}")
    else:
        print("Code contains syntax errors")


if __name__ == "__main__":
    main()

"""Utility for checking Python syntax using the AST module."""     

import ast


def is_valid(source: str) -> bool:
    try:
        ast.parse(source)
        return True
    except SyntaxError:
        return False
