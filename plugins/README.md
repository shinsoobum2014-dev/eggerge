# UAI local plugins

A plugin is a Python file at `plugins/<plugin_name>/plugin.py`.

Example:

```python
class ExamplePlugin:
    name = "Example"

    def run(self):
        return "Hello from a UAI plugin"


def register():
    return ExamplePlugin()
```

Plugins are discovered automatically, but are **not executed by default**.
To enable one, add its folder name to `enabled_plugins` in `uai.json`.
Loading a plugin executes its Python code. Only enable code you wrote or
trust. Do not put passwords, tokens, or private keys in plugin files.
