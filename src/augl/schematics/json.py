"""
json.py

This module provides a JSON loader for schema files, allowing the parsing of JSON documents.
"""

import json
from io import BufferedReader, BufferedWriter
from typing import Any, Generator

from .codec import Codec, Document


class Json(Codec):  # pylint: disable=too-few-public-methods
    """
    Loader for JSON schema files.
    """

    def dump(self, obj: Any, buffer: BufferedWriter) -> None:
        """
        Dumps the object to the specified path
        """

        buffer.write(json.dumps(obj, indent=2).encode("utf-8"))

    def load(self, buffer: BufferedReader) -> Generator[Document, None, None]:
        """
        Parses the JSON file and yields all documents found within.
        """

        data = json.load(buffer)
        if isinstance(data, list):
            for item in data:
                if isinstance(item, dict):
                    yield item
        elif isinstance(data, dict):
            yield data
