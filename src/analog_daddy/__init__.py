"""Top-level package for Analog Daddy."""

from importlib.metadata import version

from analog_daddy.config import DefaultConfig, LUTMetadata

__version__ = version("analog-daddy")

__all__ = [
    "DefaultConfig",
    "LUTMetadata",
    "__version__",
]
