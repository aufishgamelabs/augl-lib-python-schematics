"""
codec.py

This module defines the codec abstract class, which is used to load schema documents.
"""

from abc import abstractmethod
from io import BufferedReader, BufferedWriter
from typing import Any, Generator, Mapping, TypeAlias

Document: TypeAlias = Mapping[str, Any]


class Codec:  # pylint: disable=too-few-public-methods
    """
    Abstract class for schema codecs
    """

    @abstractmethod
    def dump(self, obj: Any, buffer: BufferedWriter) -> None:
        """
        Dumps the object to the specified path
        """

    @abstractmethod
    def load(self, buffer: BufferedReader) -> Generator[Document, None, None]:
        """
        Parses the file and yields all documents found within
        """
