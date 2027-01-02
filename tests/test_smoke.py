"""Smoke tests: the package installs and every planned module imports.

These catch packaging mistakes (missing __init__.py, wrong src layout, broken
build config) before any domain code exists.
"""

import importlib
from importlib.metadata import version

import pytest

import simcorp

SUBPACKAGES = ["world", "agents", "tools", "rag", "evals", "api"]


@pytest.mark.parametrize("name", SUBPACKAGES)
def test_subpackage_imports(name: str) -> None:
    module = importlib.import_module(f"simcorp.{name}")
    assert module.__doc__, f"simcorp.{name} should say what it is for"


def test_package_is_installed_from_src() -> None:
    # Proves tests run against the installed package, not a stray local folder.
    assert "src/simcorp" in simcorp.__file__.replace("\\", "/")
    assert version("simcorp") == "0.1.0"
