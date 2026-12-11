# Hermes AI TalkBack

A terminal AI assistant in Python. It sends your message to an LLM, streams the answer back, can call tools, keeps the conversation in memory, and has a voice module for recording and transcribing speech.

I built it to understand how an assistant is put together rather than to ship a product: the message loop, streaming, tool schemas, tool execution, and the audio path.

## What works today

- **Text REPL.** Type a message, the answer streams back token by token with Rich formatting.
- **LLM calls** go through the OpenAI Python SDK pointed at NVIDIA NIM (`https://integrate.api.nvidia.com/v1`). `PROVIDER=nim` is the only provider wired up.
- **Tool calling.** A small `@tool` registry builds JSON schemas from function signatures and runs the call the model asks for. Two tools exist: `read_file` and `terminal`.
- **Session memory.** The conversation is kept as a message list with a system prompt, so later turns have context.
- **Voice capture.** `voice/microphone.py` records 16 kHz mono audio to a WAV file with `sounddevice`, and `voice/stt.py` transcribes a file with `faster-whisper`.

## What is not finished

- The voice path is not connected to the chat loop. `app.py` records a clip at startup and prints its shape, then the conversation is text only. `test.py` is the separate script that records and transcribes.
- `app.py` calls `mic.record(5)`, but the first argument of `record()` is the filename, so the clip is saved as a file named `5` instead of `input.wav`.
- `faster-whisper` is used by `voice/stt.py` and `test.py` but is missing from `requirements.txt`.
- `memory/long_term.py`, `core/router.py`, `prompts/system.md`, `voice/tts.py` and `tools/web.py` are empty placeholders.
- Streaming does not send tool schemas, so tool calling only happens through the non-streaming `chat()` path.
- `__pycache__/*.pyc` files are committed in this repo.

## Layout

```
app.py                 # entry point: startup mic recording, then the REPL
config.py              # settings from environment variables
core/
  assistant.py         # ties session + LLM together
  llm.py               # NVIDIA NIM client, tool calling, streaming
  session.py           # message history and system prompt
  tool_parser.py       # fallback parser for tool calls written as text
tools/
  registry.py          # @tool decorator, JSON schema generation, dispatch
  filesystem.py        # read_file tool
  terminal.py          # terminal tool (subprocess)
voice/
  microphone.py        # sounddevice recording
  stt.py               # faster-whisper transcription
test.py                # record 5 seconds and print the transcript
```

## Setup

Requires Python 3.10+ and, for the microphone, the PortAudio system library:

```bash
# Linux
sudo apt install portaudio19-dev
# macOS
brew install portaudio
# Termux
pkg install portaudio
```

Then:

```bash
git clone https://github.com/ikraamasayed/Hermes_AI_TalkBack.git
cd Hermes_AI_TalkBack
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install faster-whisper   # only needed for transcription
cp .env.example .env         # then fill in the values
python app.py
```

`.env`:

```env
PROVIDER=nim
MODEL=meta/llama-3.1-70b-instruct
NVIDIA_API_KEY=your_key_here
```

A key for the NVIDIA API catalog is available at https://integrate.api.nvidia.com/. Keep it in `.env`. The `.gitignore` in this repo has a typo (`.evn`), so a real `.env` is not ignored yet; fix that line before you push anything.

To try the speech-to-text path on its own:

```bash
python test.py
```

## Notes

- The `terminal` tool runs whatever command the model asks for through `subprocess` with `shell=True`. That is fine for a local experiment and a bad idea anywhere else.
- The assistant prints the loaded provider and model at startup so you can see what it is talking to.

**Author:** [Ikrama Sayed](https://github.com/ikraamasayed)
