"""Command-line entry point for UCore."""

from pathlib import Path

from .config import MODULES, SYSTEM_NAME, UAI_NAME, UAI_VERSION
from .logging_config import configure_logging
from .module_manager import ModuleManager
from .plugin_manager import PluginManager
from .settings import load_settings


def show_banner() -> None:
    print("=" * 56)
    print("                    UAI CORE ENGINE")
    print("=" * 56)
    print(f"Name    : {UAI_NAME}")
    print(f"Version : {UAI_VERSION}")
    print(f"Engine  : {SYSTEM_NAME}")
    print("=" * 56)


def initialize():
    settings = load_settings()
    logger = configure_logging(settings.log_level, settings.debug)
    logger.info("Initializing UCore runtime")
    manager = ModuleManager()
    plugins = PluginManager(
        Path(settings.plugin_directory),
        settings.enabled_plugins,
        logger,
    )
    plugins.discover()
    logger.info("UCore initialization complete")
    return manager, plugins, logger


def print_help() -> None:
    print("help                 Show commands")
    print("status               Show runtime status")
    print("modules              List UAI modules")
    print("load <module>        Import an implemented module")
    print("plugins              List discovered plugins")
    print("plugin <name>        Load an enabled plugin")
    print("exit                 Shut down UAI")


def command_loop(manager: ModuleManager, plugins: PluginManager, logger) -> None:
    while True:
        try:
            command = input("\nUAI> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n[UCore] Shutdown requested.")
            break

        if not command:
            continue
        parts = command.split(maxsplit=1)
        action = parts[0].lower()
        argument = parts[1] if len(parts) > 1 else ""

        try:
            if action == "help":
                print_help()
            elif action == "status":
                states = manager.list_modules()
                ready = sum(item.implemented for item in states)
                print(f"UCore: RUNNING ({UAI_VERSION})")
                print(f"Platform modules available: {ready}/{len(MODULES)}")
                print(f"Plugins discovered: {len(plugins.list_plugins())}")
            elif action == "modules":
                for item in manager.list_modules():
                    state = "AVAILABLE" if item.implemented else "PLANNED"
                    print(f"- {item.name}: {state} — {item.description}")
            elif action == "load":
                if not argument:
                    print("Usage: load <module>")
                else:
                    module = manager.load_module(argument)
                    logger.info("Loaded module %s", argument)
                    print(f"Loaded: {module.__name__}")
            elif action == "plugins":
                entries = plugins.list_plugins()
                if not entries:
                    print("No plugins discovered.")
                for item in entries:
                    print(f"- {item['name']}: {item['status']}")
            elif action == "plugin":
                if not argument:
                    print("Usage: plugin <name>")
                else:
                    plugin = plugins.load_plugin(argument)
                    print(f"Plugin loaded: {plugin.name}")
            elif action in {"exit", "quit"}:
                logger.info("UCore shutdown requested")
                print("[UCore] Shutting down UAI...")
                break
            else:
                print("Unknown command. Type 'help'.")
        except Exception as exc:
            logger.exception("Command failed")
            print(f"Error: {exc}")


def main() -> None:
    show_banner()
    manager, plugins, logger = initialize()
    command_loop(manager, plugins, logger)


if __name__ == "__main__":
    main()
