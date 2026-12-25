# UAI — Universal Artificial Intelligence

UAI is an independent AI platform project with a local desktop application, persistent memory, local API, built-in utilities, and local language-model inference.

## Current release: UAI 0.6.0

**New:** local neural text generation through llama-cpp-python and a Qwen2.5 0.5B Instruct GGUF model. Inference runs on the user's computer using the CPU. No hosted AI API or Ollama is used.

The model weights are separate from the EXE because they are a large third-party file. The app downloads them on first use or with /model download. On Windows, the model is cached under %USERPROFILE%\.uai\models\. First download requires internet; later inference can run offline.

> This is a small third-party pretrained model integrated into UAI, not a neural model trained from scratch by UAI. Its responses and Korean ability are more limited than large cloud models. Qwen2.5 model weights are distributed under Apache-2.0.

## Download the Windows app

Every push that changes app code or the build workflow triggers a Windows build in GitHub Actions.

1. Open the repository Actions tab.
2. Select Build UAI Windows EXE.
3. Open the newest successful run.
4. Under Artifacts, download UAI-Windows-x64.
5. Extract the ZIP and run UAI.exe.

The artifact is retained for 30 days and appears only after the Windows build succeeds.

## Run from source

Requirements: Windows, Python 3.11+, and Tkinter.

```powershell
python run_uai.py
```

Or double-click start_uai.bat.

To build locally with the LLM runtime:

```powershell
python -m pip install -r requirements-build.txt
python -m PyInstaller --noconfirm --onefile --windowed --name UAI --collect-all llama_cpp run_uai.py
```

The executable is created at dist\UAI.exe.

## Model commands

```text
/model status
/model download
/model baseline
/help
/tools
/remember favorite_color=blue
/memory favorite color
/tool math.add {"a":12,"b":30}
```

Use /model download to prepare the model. The first model load and text generation can take time on a laptop. The model is small and CPU-oriented.

## Local API

```powershell
python -m core.api
```

- GET http://127.0.0.1:8765/health
- GET http://127.0.0.1:8765/history
- GET http://127.0.0.1:8765/memory
- POST http://127.0.0.1:8765/chat with JSON body {"message":"안녕"}

The API listens on loopback only by default.

## Core modules

- **UCore** — runtime, settings, logging, module and plugin management.
- **ULLM** — local GGUF model inference and tokenizer.
- **UTraining** — JSONL dataset validation and training preparation.
- **UAgent** — conservative task planning; no arbitrary shell execution.
- **UMemory** — persistent memory facade.
- **UDatabase** — SQLite chat, memory, and settings storage.
- **UReasoning** — inspectable problem-solving outlines.
- **UAPI** — localhost JSON API.
- **UStudio** — desktop chat interface.
- **Toolbox** — 116 deterministic local utilities.

## Data and safety

- Chat history and memory are stored locally in SQLite.
- Model inference runs locally after weights are downloaded.
- The API binds to localhost only by default.
- Built-in tools do not execute shell commands, make network requests, or write/overwrite arbitrary files.
- The agent currently proposes plans; sensitive or destructive actions are not automated.
- Keep passwords, API keys, and personal secrets out of chats and datasets.

## Run tests

```powershell
python -m unittest discover -s tests -v
```
