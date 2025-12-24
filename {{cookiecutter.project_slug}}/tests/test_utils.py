"""Tests for the example utilities."""

from {{ cookiecutter.project_slug }}.utils import greet


def test_greet() -> None:
    """Greet should return a well-formed greeting."""
    assert greet("Alice") == "Hello, Alice!"
