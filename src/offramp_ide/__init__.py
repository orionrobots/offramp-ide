"""offramp-ide: An off-ramp from Scratch to Python."""

from offramp_ide._version import __version__

__all__ = ["__version__"]


def main() -> None:
    """Launch offramp-ide."""
    import thonny

    thonny.main()
