"""Discovery and optional loading of UAI platform modules."""

from dataclasses import dataclass
from importlib import import_module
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

    @staticmethod
    def _is_package_implemented(package: str) -> bool:
        path = Path(package)
        return path.is_dir() and (
            (path / "__init__.py").is_file() or any(path.glob("*.py"))
        )

    def list_modules(self) -> list[ModuleInfo]:
        return [
            ModuleInfo(
                item.name, item.package, item.description,
                self._is_package_implemented(item.package),
            )
            for item in self._definitions
        ]

    def load_module(self, name: str):
        """Import a discovered module by its official UAI name."""
        definition = next(
            (item for item in self._definitions if item.name.lower() == name.lower()),
            None,
        )
        if definition is None:
            raise ValueError(f"Unknown UAI module: {name}")
        if not self._is_package_implemented(definition.package):
            raise ModuleNotFoundError(
                f"{definition.name} is planned but its package "
                f"'{definition.package}' is not implemented."
            )
        return import_module(definition.package)
