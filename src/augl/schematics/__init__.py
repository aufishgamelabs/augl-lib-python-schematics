"""
__init__.py

This module initializes the augl.schema package, setting up the necessary imports and
configurations.
"""

from .codec import Codec
from .json import Json
from .parser import parse_file
from .schematic import Schematic
from .yaml import Yaml

__all__ = ["parse_file", "Codec", "Schematic"]
