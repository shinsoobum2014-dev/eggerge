# UAI — Universal Artificial Intelligence

UAI is an independent AI platform project. Its goal is to build its own runtime, data, memory, agent, and language-model components without depending on hosted LLM APIs.

## Current release: UAI 0.5.0

UAI now includes a native desktop chat application, persistent local storage, a local JSON API, a tokenizer prototype, a transparent rule-based baseline, a conservative task planner, dataset validation, and the existing **116-tool** standard-library toolbox.

> Model status: ULLM is currently a tokenizer plus a small rule-based baseline. It is **not yet a trained neural language model** and does not provide ChatGPT-level open-ended generation. No external AI API or Ollama is required.

## Desktop app (Windows)

Requirements: Python 3.10+ and Windows with Tkinter available (normally included with the standard Python installer).

1. Download or clone this repository.
2. Open the repository folder in VS Code.
3. Open the VS Code terminal.
4. Run:

```powershell
python run_uai.py
```

Or double-click `start_uai.bat` in the repository folder.

The app stores chat history and memories in `data/uai.db`. The database is created automatically on first run.

### Chat commands

```text
/help
/tools
/remember favorite_color=blue
/memory favorite color
/tool math.add {"a":12,"b":30}
```

## Local API

The API uses only Python's standard library and listens on loopback by default:

```powershell
python -m core.api
```

- `GET http://127.0.0.1:8765/health`
- `GET http://127.0.0.1:8765/history`
- `GET http://127.0.0.1:8765/memory`
- `POST http://127.0.0.1:8765/chat` with JSON body `{"message":"안녕"}`

It intentionally refuses non-local bind addresses by default.

## Core modules

- **UCore** — runtime, settings, logging, module and plugin management.
- **ULLM** — initial tokenizer and transparent baseline response engine.
- **UTraining** — JSONL dataset validation; model training is a future milestone.
- **UAgent** — conservative task planning; no arbitrary shell execution.
- **UMemory** — persistent memory facade.
- **UDatabase** — SQLite chat, memory, and settings storage.
- **UAPI** — optional localhost JSON API.
- **UStudio** — desktop chat interface foundation.
- **Toolbox** — 116 deterministic local utilities.

## Toolbox examples

```text
tools
tools math
tool text.upper {"text":"hello"}
tool math.add {"a":12,"b":30}
tool json.format {"value":{"uai":true}}
tool hash.sha256 {"text":"UAI"}
tool system.info {}
```

Python interface:

```python
from core.toolbox import list_tools, run_tool, tool_count
print(tool_count())
print(run_tool("math.add", {"a": 12, "b": 30}))
```

## Data and safety

- Chat history and memory are stored locally in SQLite.
- The API binds to localhost only by default.
- Built-in tools do not execute shell commands, make network requests, or write/overwrite arbitrary files.
- Plugins execute Python code and must be explicitly enabled by the user.
- The agent currently proposes plans; sensitive or destructive actions are not automated.
- Keep personal secrets, passwords, and API keys out of chat and datasets.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

The repository includes tests for settings, module management, toolbox behavior, database persistence, and assistant chat. Run them locally after pulling the latest changes.
