"""Central constants and module definitions for UAI."""

from dataclasses import dataclass

UAI_NAME = "Universal Artificial Intelligence"
UAI_VERSION = "0.3.0"
SYSTEM_NAME = "UCore"


@dataclass(frozen=True)
class ModuleDefinition:
    name: str
    package: str
    description: str


MODULES = (
    ModuleDefinition("ULLM", "llm", "Language model and inference"),
    ModuleDefinition("UTraining", "training", "Model training pipeline"),
    ModuleDefinition("UAgent", "agent", "Agent planning and execution"),
    ModuleDefinition("UMemory", "memory", "Short- and long-term memory"),
    ModuleDefinition("UDatabase", "database", "Persistent data storage"),
    ModuleDefinition("UReasoning", "reasoning", "Reasoning and planning"),
)
PLANNED_MODULES = tuple(module.name for module in MODULES)

DEFAULT_SETTINGS = {
    "debug": False,
    "log_level": "INFO",
    "plugin_directory": "plugins",
    "enabled_plugins": [],
}
