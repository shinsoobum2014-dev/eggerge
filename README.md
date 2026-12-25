# UAI — Universal Artificial Intelligence

UAI is an independent AI platform project. Its goal is to implement its own core technologies rather than depend on hosted LLM APIs.

## Current release: UCore 0.4.0

This release adds a standard-library toolbox with **more than 100 callable utilities** across text processing, mathematics, JSON, CSV, dates, encoding, URL parsing, hashing, file inspection, paths, system information, and regular expressions.

### Start

Python 3.10 or newer is recommended.

```powershell
python -m core.main
```

### Toolbox commands

```text
tools                 List all built-in tools
tools text            List text tools
tools math            List math tools
tool text.upper {"text":"hello"}
tool math.add {"a":12,"b":30}
tool json.format {"value":{"uai":true}}
tool hash.sha256 {"text":"UAI"}
tool system.info {}
```

Tool arguments are JSON objects. The Python API is also available:

```python
from core.toolbox import list_tools, run_tool, tool_count

print(tool_count())
print(run_tool("math.add", {"a": 12, "b": 30}))
```

### Safety boundaries

The built-in toolbox performs deterministic local operations. It does not execute shell commands, make network requests, or write/overwrite files. File reading is limited to existing UTF-8 files up to 1 MB. Plugins execute Python code and must be explicitly enabled by the user.

### Existing UCore features

- JSON settings and validation.
- Console/file logging.
- Module discovery and loading.
- Explicitly enabled local plugins.
- Protocol interfaces for language models, memory, agents, and reasoning.
- Command shell and unit tests.

### Not yet implemented

The 100+ toolbox utilities are not a trained language model. Actual ULLM inference and training, persistent long-term memory, database services, autonomous agent planning, reasoning algorithms, web server/API, and Studio UI remain separate development milestones. The repository labels planned work honestly rather than presenting placeholders as completed AI.

## Run tests

```powershell
python -m unittest discover -s tests -v
```
