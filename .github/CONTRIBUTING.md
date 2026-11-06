# Contributing to Hermes AI TalkBack

This is a learning prototype for a voice-enabled CLI assistant. Contributions welcome!

## Priority Areas

1. **Complete the voice pipeline**: Add speech-to-text (Whisper) and text-to-speech
2. **Fix dependencies**: Ensure `requirements.txt` is complete
3. **Improve configuration**: Migrate to `pydantic-settings`
4. **Add tests**: Unit tests for registry, session, tools

## Development Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your NVIDIA_API_KEY
python app.py
```

## Code Style

- Python: PEP 8, `black`, `ruff`
- Type hints encouraged
- Conventional Commits

## Adding Tools

1. Create a new file in `tools/` (e.g., `tools/weather.py`)
2. Use `@tool` decorator from `tools.registry`
3. Import in `tools/__init__.py` to auto-register
4. Document in README

## Questions?

Open an issue with the `question` label.