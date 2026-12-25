"""Local plugin discovery with explicit enablement."""

import importlib.util
import re
from pathlib import Path


_NAME_PATTERN = re.compile(r"^[a-zA-Z][a-zA-Z0-9_-]{0,63}$")


class PluginManager:
    """Plugins live in <plugin_directory>/<name>/plugin.py.

    Plugin code is executable Python. Only load plugins that the user has
    explicitly listed in uai.json under enabled_plugins.
    """

    def __init__(self, directory: Path, enabled: tuple[str, ...], logger) -> None:
        self.directory = directory
        self.enabled = set(enabled)
        self.logger = logger
        self._discovered: dict[str, Path] = {}
        self._loaded: dict[str, object] = {}

    def discover(self) -> list[str]:
        self._discovered.clear()
        if not self.directory.exists():
            return []
        for entry in sorted(self.directory.iterdir()):
            if not entry.is_dir() or not _NAME_PATTERN.fullmatch(entry.name):
                continue
            candidate = (entry / "plugin.py").resolve()
            try:
                candidate.relative_to(self.directory.resolve())
            except ValueError:
                continue
            if candidate.is_file():
                self._discovered[entry.name] = candidate
        self.logger.info("Discovered %d local plugins", len(self._discovered))
        return list(self._discovered)

    def list_plugins(self) -> list[dict[str, str]]:
        return [
            {
                "name": name,
                "status": (
                    "LOADED" if name in self._loaded else
                    "ENABLED" if name in self.enabled else "DISABLED"
                ),
            }
            for name in self._discovered
        ]

    def load_plugin(self, name: str):
        if name not in self._discovered:
            raise ValueError(f"Plugin '{name}' was not discovered.")
        if name not in self.enabled:
            raise PermissionError(
                f"Plugin '{name}' is not enabled. Add it to enabled_plugins in uai.json."
            )
        if name in self._loaded:
            return self._loaded[name]

        path = self._discovered[name]
        spec = importlib.util.spec_from_file_location(f"uai_plugin_{name}", path)
        if spec is None or spec.loader is None:
            raise ImportError(f"Could not create an import loader for plugin '{name}'.")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        if not hasattr(module, "register"):
            raise TypeError("A plugin must define register() returning a plugin object.")
        plugin = module.register()
        if not hasattr(plugin, "name"):
            raise TypeError("The registered plugin object must have a 'name' attribute.")
        self._loaded[name] = plugin
        self.logger.info("Loaded plugin %s", name)
        return plugin
