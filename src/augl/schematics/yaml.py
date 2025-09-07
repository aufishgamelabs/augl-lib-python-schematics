"""
yaml.py

This module provides a YAML loader for schema files, allowing the parsing of YAML documents
"""

from io import BufferedReader, BufferedWriter
from typing import Any, Generator

import yaml

from .codec import Codec, Document


class Yaml(Codec):  # pylint: disable=too-few-public-methods
    """
    Loader for YAML schema files.
    """

    def dump(self, obj: Any, buffer: BufferedWriter) -> None:
        """
        Dumps the object to the specified path
        """
        yaml.dump(obj, buffer)

    def load(self, buffer: BufferedReader) -> Generator[Document, None, None]:
        """
        Parses the YAML file and yields all documents found within.
        """

        for doc in yaml.load_all(buffer, yaml.SafeLoader):
            if isinstance(doc, dict):
                yield doc
