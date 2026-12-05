"""Compatibility package for importing from the checkout's parent directory."""

from pathlib import Path

__path__ = [str(Path(__file__).parent / 'rupert_config')]

from .rupert_config import RupertConfig  # pylint: disable=wrong-import-position

__all__ = ['RupertConfig']
