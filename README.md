# JARVIS AI Assistant

A privacy-friendly, JARVIS-inspired voice assistant starter written in Python.

## Features

- Wake-word listening
- Speech-to-text with Google Speech Recognition
- AI responses through an OpenAI-compatible API
- Text-to-speech output
- Built-in commands for time, date, browser, and app control
- Conversation memory

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `OPENAI_API_KEY` in `.env`, then run:

```bash
python main.py
```

## Usage

Say **"Jarvis"** to activate the assistant, or ask to exit with **"goodbye"**.

Examples:

- "Jarvis, what time is it?"
- "Jarvis, open YouTube"
- "Jarvis, tell me a short joke"
- "Jarvis, search for Python tutorials"

## Configuration

- `OPENAI_API_KEY`: API key for an OpenAI-compatible provider
- `OPENAI_MODEL`: Model name (default: `gpt-4o-mini`)
- `OPENAI_BASE_URL`: Optional API base URL
- `WAKE_WORD`: Activation word (default: `jarvis`)

## License

MIT
