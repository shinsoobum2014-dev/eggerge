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
    ModuleDefinition("ULLM", "llm", "Tokenizer and transparent baseline response engine"),
    ModuleDefinition("UTraining", "training", "JSONL dataset validation and training preparation"),
    ModuleDefinition("UAgent", "agent", "Conservative task planning"),
    ModuleDefinition("UMemory", "memory", "SQLite-backed persistent memory"),
    ModuleDefinition("UDatabase", "database", "SQLite conversation and memory database"),
    ModuleDefinition("UReasoning", "reasoning", "Reasoning and planning interfaces"),
)

PLANNED_MODULES = tuple(module.name for module in MODULES)

DEFAULT_SETTINGS = {
    "debug": False,
    "log_level": "INFO",
    "plugin_directory": "plugins",
    "enabled_plugins": [],
}
