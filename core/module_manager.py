"""Discovery and optional loading of UAI platform modules."""

from dataclasses import dataclass
from importlib import import_module
from importlib.util import find_spec
from pathlib import Path

from .config import MODULES, ModuleDefinition


@dataclass(frozen=True)
class ModuleInfo:
    name: str
    package: str
    description: str
    implemented: bool


class ModuleManager:
    """Discovers known UAI packages and imports them only on request."""

    def __init__(self, definitions: tuple[ModuleDefinition, ...] = MODULES) -> None:
        self._definitions = definitions

    def list_modules(self) -> list[ModuleInfo]:
        result = []
        for definition in self._definitions:
            try:
                implemented = find_spec(definition.package) is not None
            except (ImportError, ModuleNotFoundError, ValueError):
                implemented = False
            result.append(ModuleInfo(
                definition.name, definition.package,
                definition.description, implemented,
            ))
        return result

    def load_module(self, name: str):
        """Import a discovered module by its official UAI name."""
        definition = next(
            (item for item in self._definitions if item.name.lower() == name.lower()),
            None,
        )
        if definition is None:
            raise ValueError(f"Unknown UAI module: {name}")
        if find_spec(definition.package) is None:
            raise ModuleNotFoundError(
                f"{definition.name} is planned but its package "
                f"'{definition.package}' is not installed."
            )
        return import_module(definition.package)
