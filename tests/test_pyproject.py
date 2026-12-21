"""Tests for project metadata declared in pyproject.toml."""

from __future__ import annotations

import tomllib
from pathlib import Path

import quantamap

PYPROJECT = Path(__file__).resolve().parent.parent / "pyproject.toml"


def _load() -> dict:
    with PYPROJECT.open("rb") as fh:
        return tomllib.load(fh)


def test_project_name_is_quantamap() -> None:
    assert _load()["project"]["name"] == "quantamap"


def test_build_system_configured() -> None:
    build = _load()["build-system"]
    assert build["build-backend"] == "setuptools.build_meta"
    assert "setuptools" in build["requires"][0]


def test_version_matches_package() -> None:
    assert _load()["project"]["version"] == quantamap.__version__