"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import quantamap


def test_version_is_set() -> None:
    assert quantamap.__version__
