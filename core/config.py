"""Central constants and module definitions for UAI."""

from dataclasses import dataclass

UAI_NAME = "Universal Artificial Intelligence"
UAI_VERSION = "0.5.0"
SYSTEM_NAME = "UCore"


@dataclass(frozen=True)
class ModuleDefinition:
    name: str
    package: str
    description: str


MODULES = (
    ModuleDefinition("ULLM", "core.llm", "Tokenizer and transparent baseline response engine"),
    ModuleDefinition("UTraining", "core.training", "JSONL dataset validation and training preparation"),
    ModuleDefinition("UAgent", "core.agent", "Conservative task planning"),
    ModuleDefinition("UMemory", "core.memory", "SQLite-backed persistent memory"),
    ModuleDefinition("UDatabase", "core.database", "SQLite conversation and memory database"),
    ModuleDefinition("UReasoning", "core.reasoning", "Inspectable problem-solving outlines"),
    ModuleDefinition("UAPI", "core.api", "Loopback-only JSON API"),
    ModuleDefinition("UStudio", "core.desktop", "Tkinter desktop chat application"),
)

PLANNED_MODULES = tuple(module.name for module in MODULES)

DEFAULT_SETTINGS = {
    "debug": False,
    "log_level": "INFO",
    "plugin_directory": "plugins",
    "enabled_plugins": [],
}
