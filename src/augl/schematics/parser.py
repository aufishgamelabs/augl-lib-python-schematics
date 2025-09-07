"""
parser.py

This module provides functionality to parse schema files in various formats
such as YAML and JSON, and convert them into Schema objects.
"""

from importlib import import_module
from pathlib import Path
from types import ModuleType
from typing import (
    Any,
    Generator,
    List,
    Mapping,
    MutableMapping,
    Optional,
    Set,
    TypeVar,
    Union,
)

from augl.logging import getLogger

from .codec import Codec
from .json import Json
from .schematic import Schematic, SchematicError
from .value import Value
from .yaml import Yaml

T = TypeVar("T", bound=Schematic)

logger = getLogger("augl.schematics.parser")


RESERVED_FIELDS: Set[str] = {"kind"}

_modules: MutableMapping[str, ModuleType] = {}


class SchematicFileExtensionError(Exception):
    """Raised when an unsupported file extension is encountered."""


def from_extension(ext: str) -> Codec:
    """
    Returns the appropriate codec for the given file extension.
    """

    match ext.lower():
        case ".yaml" | ".yml":
            return Yaml()
        case ".json":
            return Json()
        case _:
            raise SchematicFileExtensionError(f"Unsupported file extension: {ext}")


def parse_file(
    path: Path, codec: Optional[Codec] = None
) -> Generator[Schematic, None, None]:
    """
    Loads a monifest file and yields Manifest objects.
    """

    if codec is None:
        codec: Codec = from_extension(path.suffix)

    logger.debug("Using codec %s for file %s", type(codec).__name__, path)
    for obj in codec.load(path.open("rb")):
        schema = _parse_obj(obj, path)
        if isinstance(schema, Schematic):
            logger.debug("Parsed schematic of kind %s", type(schema).__name__)
            yield schema


def _parse_obj(obj: Any, path: Path) -> Any:
    """
    Parses a dictionary into a Pydantic model based on the "kind" field.
    """

    if isinstance(obj, Mapping) and "kind" in obj:
        kind = _kind_from_dot_path(obj["kind"])

        try:
            logger.debug("Parsing object of kind %s", obj["kind"])
            val: Union[Schematic, Value] = kind(
                **{
                    key: _parse_obj(value, path)
                    for key, value in obj.items()
                    if key != "kind"
                }
            )

            if isinstance(val, Value):
                logger.debug("Found value of kind %s", type(val).__name__)
                return _parse_obj(val.resolve(), path)

            val.source_file = path
            return val
        except TypeError as err:
            raise SchematicError(
                f"Error parsing object of kind {obj['kind']} from {path}: {err}"
            ) from err

    if isinstance(obj, Mapping):
        return {key: _parse_obj(value, path) for key, value in obj.items()}

    if isinstance(obj, List):
        return [_parse_obj(value, path) for value in obj]

    return obj


class KindNotFoundError(Exception):
    """Raised when a kind cannot be found by its dot path."""


def _kind_from_dot_path(class_path: str) -> type:
    """
    Looks up a class by its full path (e.g., "module.ClassName").
    """

    try:
        module, kind = class_path.rsplit(".", 1)
        logger.debug("Loading kind %s from module %s", kind, module)
        if module not in _modules:
            _modules[module] = import_module(module)
        return getattr(_modules[module], kind)
    except ValueError as err:
        raise SchematicError(f"Invalid class path: {class_path}") from err
