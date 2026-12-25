# UAI — Universal Artificial Intelligence

UAI is an independent AI platform project. The goal is to design and implement its core technologies: a language model (ULLM), training pipeline (UTraining), autonomous agent (UAgent), memory (UMemory), database (UDatabase), reasoning system (UReasoning), API, and Studio.

## Official technical direction

- Primary language: Python
- Architecture: multi-language where useful; optional Rust components may be introduced later for measured performance bottlenecks.
- LLM goal: design an architecture that can scale toward large language models. Actual training scale will depend on available compute and datasets.
- Agent: autonomous planning and execution with explicit approval gates for sensitive actions.
- Development principle: implement and document core components rather than depending on hosted LLM APIs.

## Repository layout

```text
core/       UCore runtime and module management
llm/        ULLM tokenizer, model, and inference
training/   datasets and training pipeline
agent/      autonomous agent and approval controls
memory/     short- and long-term memory
database/   storage layer
reasoning/  reasoning and planning
tools/      controlled tool integrations
api/        service API
studio/     user interface
models/     model artifacts (not committed by default)
datasets/   datasets (not committed by default)
tests/      automated tests
```

## Run UCore

Python 3.10 or newer is recommended.

```powershell
python --version
python -m core.main
```

Commands in the initial shell: `help`, `status`, `modules`, `exit`.

## Project status

Version: `0.2.0` — initial UCore scaffold. Modules shown as planned are not yet implemented; the runtime reports them as planned rather than claiming they are ready.

## Safety

UAgent must request user approval before destructive file operations, external data transmission, purchases, account changes, or other sensitive actions. Never store credentials or API keys in source control.
