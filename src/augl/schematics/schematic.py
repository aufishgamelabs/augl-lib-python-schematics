"""
schematic.py

This module defines the base Schematic class and related functionality.
"""

from pathlib import Path
from typing import Optional

from pydantic import BaseModel


class SchematicError(Exception):
    """Raised when there is an error with a schematic."""


class Schematic(BaseModel):
    """
    Base class for all schematics.
    """

    _source_file: Optional[Path] = None

    @property
    def source_file(self) -> Path:
        """
        Returns the source file of the schematic.
        """

        if self._source_file is None:
            raise SchematicError("Source file not set")
        return self._source_file

    @source_file.setter
    def source_file(self, value: Path):
        if self._source_file is not None:
            raise SchematicError("Source file already set")
        self._source_file = value
