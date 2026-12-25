"""JSON-based runtime settings with safe defaults."""

import json
from dataclasses import dataclass
from pathlib import Path

from .config import DEFAULT_SETTINGS


@dataclass(frozen=True)
class Settings:
    debug: bool
    log_level: str
    plugin_directory: str
    enabled_plugins: tuple[str, ...]


def load_settings(path: str | Path = "uai.json") -> Settings:
    config_path = Path(path)
    values = dict(DEFAULT_SETTINGS)
    if config_path.exists():
        try:
            loaded = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"Could not read settings file {config_path}: {exc}") from exc
        if not isinstance(loaded, dict):
            raise ValueError("Settings file must contain a JSON object.")
        values.update(loaded)

    level = str(values["log_level"]).upper()
    if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        raise ValueError("log_level must be DEBUG, INFO, WARNING, ERROR, or CRITICAL.")
    enabled = values["enabled_plugins"]
    if not isinstance(enabled, list) or not all(isinstance(x, str) for x in enabled):
        raise ValueError("enabled_plugins must be a list of plugin names.")
    return Settings(
        debug=bool(values["debug"]),
        log_level=level,
        plugin_directory=str(values["plugin_directory"]),
        enabled_plugins=tuple(enabled),
    )
