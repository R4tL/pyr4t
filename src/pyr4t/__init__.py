"""This module provides the main interface for the pyr4t package."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("pyr4t")
except PackageNotFoundError:
    __version__ = "0.1.0"
