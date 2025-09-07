"""
value.py

This module defines the Value schematic, which represents a value looked up while the
objects are built.
"""

from abc import abstractmethod
from typing import Any, Optional
import os

from pydantic import BaseModel


class SchematicValueError(Exception):
    """Raised when there is an error resolving a schematic value."""


class Value(BaseModel):
    """
    Represents a value looked up while the objects are built.
    """

    default: Optional[Any] = None

    @abstractmethod
    def resolve(self) -> Any:
        """
        Resolves the value by looking it up using the key.
        """


class EnvironmentValue(Value):
    """
    Represents a value looked up from the environment variables.
    """

    key: str

    def resolve(self) -> Any:
        try:
            return os.getenv(self.key, self.default)
        except Exception as err:
            raise SchematicValueError(
                f"Error resolving environment variable {self.key}: {err}"
            ) from err
