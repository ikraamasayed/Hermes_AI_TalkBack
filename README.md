# Hermes AI TalkBack

A voice-enabled CLI AI assistant ("Jarvis") built for local use, designed to run on Android via Termux. Features microphone input, streaming LLM responses, session memory, and a tool registry for file/terminal operations.

## Technologies Used

- **Python 3.10+** – Core language
- **Rich** – Terminal UI (panels, colored output, input prompts)
- **OpenAI Python SDK** – LLM client (configured for NVIDIA NIM endpoints)
- **python-dotenv** – Environment configuration
- **sounddevice + soundfile** – Microphone recording (WAV)
- **Custom tool registry** – Function-calling abstraction for file/terminal tools

## Features

- **Voice input**: Records audio from microphone (5-second chunks via `sounddevice`)
- **Streaming responses**: Token-by-token output from LLM using `stream=True`
- **Session memory**: Maintains conversation history across turns
- **Tool calling**: Built-in tools for `read_file` and `terminal` execution
- **NVIDIA NIM integration**: Pre-configured for NVIDIA's OpenAI-compatible API
- **Termux-friendly**: Designed to run on Android via Termux

## Architecture

```
app.py                 # Entry point: mic recording + REPL loop
config.py              # Settings via environment variables (pydantic-like dataclass)
core/
  assistant.py         # Orchestrates session + LLM streaming
  llm.py               # OpenAI client + tool calling logic
  session.py           # Conversation history (list of message dicts)
  tool_parser.py       # Parses tool calls from raw LLM content (fallback)
tools/
  registry.py          # @tool decorator + JSON schema generation
  filesystem.py        # read_file tool
  terminal.py          # terminal command execution tool
  web.py               # (placeholder)
voice/
  microphone.py        # sounddevice recording to WAV
```

## Setup

### Prerequisites

- Python 3.10+
- `sounddevice` system dependencies (PortAudio)
  - Linux: `sudo apt install portaudio19-dev`
  - macOS: `brew install portaudio`
  - Windows: usually works out of the box
  - Termux: `pkg install portaudio`

### Installation

```bash
git clone https://github.com/ikraamasayed/Hermes_AI_TalkBack.git
cd Hermes_AI_TalkBack

python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\Activate.ps1 on Windows

pip install -r requirements.txt
```

### Configuration

Create a `.env` file:

```env
PROVIDER=nim
MODEL=meta/llama-3.1-70b-instruct
NVIDIA_API_KEY=your_nvidia_nim_key_here
```

Get a key at: https://integrate.api.nvidia.com/

### Run

```bash
python app.py
```

The app will:
1. Record 5 seconds of audio (saved to `input.wav`)
2. Print provider/model info
3. Start the REPL: type `exit` or `quit` to stop

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `Ctrl+C` | Interrupt current operation / exit REPL |
| `Ctrl+L` | Clear terminal |
| `↑` / `↓` | Command history (readline) |
| Type `exit` or `quit` | Graceful shutdown |

## How It Works

1. **Microphone**: `voice/microphone.py` records 5s of audio at 16kHz mono → WAV file
2. **REPL Loop**: `app.py` runs a `console.input()` loop with Rich formatting
## Technologies Used

- **Python 3.10+** – Core language
- **Rich** – Terminal UI (panels, colored output, input prompts)
- **OpenAI Python SDK** – LLM client (configured for NVIDIA NIM endpoints)
- **python-dotenv** – Environment configuration
- **sounddevice + soundfile** – Microphone recording (WAV)
- **Custom tool registry** – Function-calling abstraction for file/terminal operations

## Features

- **Voice input**: Records audio from microphone (5-second chunks via `sounddevice`)
- **Streaming responses**: Token-by-token output from LLM using `stream=True`
- **Session memory**: Maintains conversation history across turns
- **Tool calling**: Built-in tools for `read_file` and `terminal` execution
- **NVIDIA NIM integration**: Pre-configured for NVIDIA's OpenAI-compatible API
- **Termux-friendly**: Designed to run on Android via Termux

## Architecture

```
app.py                 # Entry point: mic recording + REPL loop
config.py              # Settings via environment variables (pydantic-like dataclass)
core/
  assistant.py         # Orchestrates session + LLM streaming
  llm.py               # OpenAI client + tool calling logic
  session.py           # Conversation history (list of message dicts)
  tool_parser.py       # Parses tool calls from raw LLM content (fallback)
tools/
  registry.py          # @tool decorator + JSON schema generation
  filesystem.py        # read_file tool
  terminal.py          # terminal command execution tool
  web.py               # (placeholder)
voice/
  microphone.py        # sounddevice recording to WAV
```
