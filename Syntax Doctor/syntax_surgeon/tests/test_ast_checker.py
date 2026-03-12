import pytest

from syntax_surgeon import ast_checker


def test_valid_code():
    assert ast_checker.is_valid("x = 1")


def test_invalid_code():
    assert not ast_checker.is_valid("x =")
