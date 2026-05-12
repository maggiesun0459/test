from __future__ import annotations

import importlib.metadata

import test as m


def test_version() -> None:
    assert importlib.metadata.version("test") == m.__version__
