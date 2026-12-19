# Copyright © LFV

import tomllib
from pathlib import Path

from packaging.specifiers import SpecifierSet

PYPROJECT = Path(__file__).resolve().parents[3] / "pyproject.toml"


def _poetry_specifier() -> SpecifierSet:
    data = tomllib.loads(PYPROJECT.read_text())
    constraint = data["tool"]["poetry"]["dependencies"]["poetry"]
    if constraint[0].isdigit():
        constraint = f"=={constraint}"
    return SpecifierSet(constraint.replace(" ", ""))


def test_poetry_constraint_accepts_any_supported_poetry_2x():
    spec = _poetry_specifier()
    for version in ("2.3.0", "2.5.2", "2.5.3", "2.9.0"):
        assert version in spec, f"poetry {version} must not be excluded by the plugin's dependency on poetry"


def test_poetry_constraint_excludes_poetry_3():
    assert "3.0.0" not in _poetry_specifier()
