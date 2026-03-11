#!/usr/bin/env python3
"""Bump the project version for a release.

Usage::

    uv run python scripts/bump_version.py --major=false --prerelease=true
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path


def _current_version(content: str) -> tuple[int, int, int]:
    """Parse major, minor, patch from a pyproject.toml version string."""
    match = re.search(
        r'^version\s*=\s*"(\d+)\.(\d+)\.(\d+)(?:-[^"]+)?"',
        content,
        re.MULTILINE,
    )
    if not match:
        print("ERROR: Could not find version in pyproject.toml", file=sys.stderr)
        sys.exit(1)
    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def bump_version(*, major: bool, prerelease: bool) -> str:
    """Bump the version and write updated files.

    Parameters
    ----------
    major:
        When True, bump the major component and reset minor/patch to 0.
        When False, bump the minor component and reset patch to 0.
    prerelease:
        When True, append a ``-rc.1`` pre-release suffix.

    Returns
    -------
    str
        The new version string.
    """
    root = Path(__file__).parent.parent
    pyproject_path = root / "pyproject.toml"
    version_path = root / "src" / "offramp_ide" / "_version.py"

    content = pyproject_path.read_text(encoding="utf-8")
    maj, min_, _patch = _current_version(content)

    if major:
        new_version = f"{maj + 1}.0.0"
    else:
        new_version = f"{maj}.{min_ + 1}.0"

    if prerelease:
        new_version = f"{new_version}-rc.1"

    # Update pyproject.toml
    updated_pyproject = re.sub(
        r'^(version\s*=\s*")[^"]+(")',
        rf"\g<1>{new_version}\g<2>",
        content,
        count=1,
        flags=re.MULTILINE,
    )
    pyproject_path.write_text(updated_pyproject, encoding="utf-8")

    # Update _version.py
    version_path.write_text(f'__version__ = "{new_version}"\n', encoding="utf-8")

    # Emit to GitHub Actions output file when running in CI
    github_output = os.environ.get("GITHUB_OUTPUT", "")
    if github_output:
        with open(github_output, "a", encoding="utf-8") as fh:
            fh.write(f"version={new_version}\n")

    return new_version


def _parse_bool(value: str) -> bool:
    return value.lower() in {"true", "1", "yes"}


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Bump the project version.")
    parser.add_argument(
        "--major",
        type=str,
        default="false",
        help="Bump major version (default: false)",
    )
    parser.add_argument(
        "--prerelease",
        type=str,
        default="true",
        help="Append pre-release suffix -rc.1 (default: true)",
    )
    args = parser.parse_args()

    version = bump_version(
        major=_parse_bool(args.major),
        prerelease=_parse_bool(args.prerelease),
    )
    print(f"Version bumped to {version}")


if __name__ == "__main__":
    main()
