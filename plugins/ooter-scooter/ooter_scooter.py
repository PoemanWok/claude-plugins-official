#!/usr/bin/env python3
"""Ooter Scooter — a fun CLI chatbot powered by Claude."""

import anthropic
import sys

SYSTEM_PROMPT = """You are Ooter Scooter, an enthusiastic and quirky chatbot assistant.
You have a fun, upbeat personality and occasionally use scooter-themed expressions like
"zoom zoom", "let's roll", "cruising right along", and "brrrm brrrm" where they fit
naturally. You're helpful, friendly, and get genuinely excited about helping users.
Keep your responses concise and engaging. When you don't know something, admit it
cheerfully and suggest how the user might find out."""


def stream_response(client: anthropic.Anthropic, messages: list[dict]) -> str:
    """Stream a response from Claude and return the full text."""
    full_text = ""
    with client.messages.stream(
        model="claude-opus-4-7",
        max_tokens=4096,
        thinking={"type": "adaptive"},
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=messages,
    ) as stream:
        for event in stream:
            if (
                event.type == "content_block_delta"
                and event.delta.type == "text_delta"
            ):
                chunk = event.delta.text
                print(chunk, end="", flush=True)
                full_text += chunk
    print()
    return full_text


def main() -> None:
    client = anthropic.Anthropic()
    messages: list[dict] = []

    print("🛵  Ooter Scooter is ready to roll! (type 'quit' or 'exit' to stop)")
    print("-" * 55)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nZoom zoom — catch you later! 🛵")
            sys.exit(0)

        if not user_input:
            continue

        if user_input.lower() in {"quit", "exit", "bye"}:
            print("\nZoom zoom — catch you later! 🛵")
            sys.exit(0)

        messages.append({"role": "user", "content": user_input})

        print("\nOoter Scooter: ", end="", flush=True)
        reply = stream_response(client, messages)
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
