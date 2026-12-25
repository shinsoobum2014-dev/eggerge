"""Command-line entry point for UCore."""

from .config import PLANNED_MODULES, SYSTEM_NAME, UAI_NAME, UAI_VERSION
from .module_manager import ModuleManager


def show_banner() -> None:
    print("=" * 52)
    print("                 UAI CORE ENGINE")
    print("=" * 52)
    print(f"Name    : {UAI_NAME}")
    print(f"Version : {UAI_VERSION}")
    print(f"Engine  : {SYSTEM_NAME}")
    print("=" * 52)


def initialize() -> ModuleManager:
    print("\n[UCore] Initializing runtime...")
    manager = ModuleManager(PLANNED_MODULES)
    for module in manager.list_modules():
        state = "IMPLEMENTED" if module.implemented else "PLANNED"
        print(f"[MODULE] {module.name}: {state}")
    print("[UCore] Initialization complete.")
    return manager


def command_loop(manager: ModuleManager) -> None:
    while True:
        try:
            command = input("\nUAI> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n[UCore] Shutdown requested.")
            break

        if command == "help":
            print("help    - Show available commands")
            print("status  - Show runtime status")
            print("modules - List planned and implemented modules")
            print("exit    - Shut down UAI")
        elif command == "status":
            print(f"UCore: RUNNING ({UAI_VERSION})")
            implemented = sum(item.implemented for item in manager.list_modules())
            print(f"Platform modules implemented: {implemented}/{len(PLANNED_MODULES)}")
        elif command == "modules":
            for item in manager.list_modules():
                state = "IMPLEMENTED" if item.implemented else "PLANNED"
                print(f"- {item.name}: {state}")
        elif command in {"exit", "quit"}:
            print("[UCore] Shutting down UAI...")
            break
        elif command:
            print("Unknown command. Type 'help'.")


def main() -> None:
    show_banner()
    manager = initialize()
    command_loop(manager)


if __name__ == "__main__":
    main()
