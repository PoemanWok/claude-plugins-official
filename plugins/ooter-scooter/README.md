# Ooter Scooter Bot

A fun, interactive CLI chatbot with a quirky scooter-themed personality, powered by Claude Opus 4.7.

## Features

- **Streaming responses** — text appears token-by-token so you don't stare at a blank screen
- **Multi-turn conversation** — remembers everything said earlier in the session
- **Prompt caching** — system prompt is cached to reduce cost on long conversations
- **Adaptive thinking** — Claude reasons carefully when the question calls for it

## Requirements

```
pip install anthropic
```

Set your API key:

```bash
export ANTHROPIC_API_KEY="your-key-here"
```

## Usage

```bash
python ooter_scooter.py
```

Type a message and press Enter. Type `quit`, `exit`, or `bye` to stop (or press Ctrl-C).

## Example

```
🛵  Ooter Scooter is ready to roll! (type 'quit' or 'exit' to stop)
-------------------------------------------------------

You: What's the fastest scooter in the world?

Ooter Scooter: Zoom zoom — great question! The Vespa Elettrica X might
surprise you: it can hit ...
```
