"""Tests for offramp_ide package metadata."""

import re

from offramp_ide._version import __version__


def test_version_is_string() -> None:
    """Version MUST be a string."""
    assert isinstance(__version__, str)


def test_version_format() -> None:
    """Version MUST follow semver format (major.minor.patch or with pre-release suffix)."""
    semver_pattern = r"^\d+\.\d+\.\d+(-[a-zA-Z0-9.]+)?$"
    assert re.match(semver_pattern, __version__), f"Invalid version: {__version__!r}"
