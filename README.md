# UAI — Universal Artificial Intelligence

UAI is an independent AI platform project. Its goal is to implement its own core technologies instead of depending on hosted LLM APIs.

## Official technical direction

- Primary language: Python.
- Architecture: modular and extensible; optional Rust components may be considered later for measured performance bottlenecks.
- Model: build a small language-model prototype first, then scale the architecture as compute and data become available.
- Agent: autonomous planning with explicit approval gates for sensitive actions.
- Principle: distinguish implemented features from planned modules; never report a placeholder as a working AI model.

## Current release: UCore 0.3.0

Implemented in this milestone:
- Module registry and local package discovery.
- JSON settings with validated defaults.
- Console and file logging (`logs/uai.log`).
- Local plugin discovery and explicit opt-in loading.
- Protocol interfaces for language models, memory, agents, and reasoning.
- Command shell: `help`, `status`, `modules`, `load`, `plugins`, `plugin`, `exit`.
- Basic unit tests using Python's standard library.

Not implemented yet: actual ULLM inference/training, persistent UMemory/UDatabase, autonomous UAgent execution, and UReasoning algorithms. Their interfaces and integration points are groundwork, not finished AI capabilities.

## Repository layout

```text
core/       UCore runtime, settings, logging, plugins, interfaces
llm/        future ULLM model and inference package
training/   future training pipeline
agent/      future agent and approval controls
memory/     future memory system
database/   future storage layer
reasoning/  future reasoning and planning
plugins/    local optional plugins
models/     model artifacts (not committed)
datasets/   datasets (not committed)
tests/      automated tests
```

## Run on Windows

Python 3.10 or newer is recommended. In VS Code's terminal, from the repository root:

```powershell
python --version
python -m core.main
```

Run tests:

```powershell
python -m unittest discover -s tests -v
```

To create your personal settings file, copy `uai.example.json` to `uai.json`. The local `uai.json` is ignored by Git so personal settings are not committed.

## Plugins

A plugin lives at `plugins/<name>/plugin.py` and defines a `register()` function. Plugins are discovered but not executed unless explicitly listed in `enabled_plugins` in `uai.json`. Loading plugin code executes Python; enable only code you wrote or trust. See [plugins/README.md](plugins/README.md).

## Safety

UAgent must require user approval before destructive file operations, external data transmission, purchases, account changes, or other sensitive actions. Never commit credentials, API keys, or private datasets.
