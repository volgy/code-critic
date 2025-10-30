from importlib.metadata import PackageNotFoundError, version

"""Code Critic package."""


try:
    __version__ = version("code-critic")
except PackageNotFoundError:
    __version__ = "unknown"

__all__ = ["__version__"]
