"""Simple module registry for the first UCore milestone."""

from dataclasses import dataclass
from importlib.util import find_spec


@dataclass(frozen=True)
class ModuleInfo:
    name: str
    package: str
    implemented: bool


class ModuleManager:
    """Tracks planned modules and checks whether packages exist."""

    def __init__(self, modules: tuple[str, ...]) -> None:
        self._modules = modules

    def list_modules(self) -> list[ModuleInfo]:
        result: list[ModuleInfo] = []
        for name in self._modules:
            package = name.lower()
            result.append(
                ModuleInfo(
                    name=name,
                    package=package,
                    implemented=find_spec(package) is not None,
                )
            )
        return result
