"""Smoke test: the package is installed in the environment, not just on the path."""

from importlib.metadata import version

import hybrid_rag


def test_package_is_installed() -> None:
    assert hybrid_rag.__doc__
    assert version("hybrid-rag")
