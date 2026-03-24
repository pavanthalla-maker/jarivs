"""Interactive command-line interface for Jarvis."""

from __future__ import annotations

import os
import sys

from jarvis.assistant import Assistant
from jarvis.config import Config
from jarvis.plugins import discover_plugins, get_plugins
from jarvis.utils.history import History

BANNER = r"""
     _   _    ______  __     __ ___  ____
    | | / \  |  _ \ \ \   / /|_ _|/ ___|
 _  | |/ _ \ | |_) | \ \ / /  | | \___ \
| |_| / ___ \|  _ <   \ V /   | |  ___) |
 \___/_/   \_\_| \_\   \_/   |___||____/

"""


def run() -> None:
    """Start the interactive Jarvis CLI session."""
    config = Config.load()
    discover_plugins()
    plugins = get_plugins()
    assistant = Assistant(config)
    history = History()

    print(BANNER)
    print(f"  {config.assistant_name} v0.1.0 — Type 'help' to see commands.\n")

    if assistant.available:
        print("  AI chat is enabled.\n")
    else:
        print("  AI chat is disabled (no API key or openai package).\n")

    while True:
        try:
            user_input = input(f"{config.assistant_name}> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        history.add(user_input)

        parts = user_input.split(None, 1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        if command in ("exit", "quit"):
            print("Goodbye!")
            break
        elif command == "clear":
            os.system("cls" if sys.platform == "win32" else "clear")
            continue
        elif command == "history":
            print(history.show())
            continue
        elif command in plugins:
            result = plugins[command].execute(args)
            print(result)
        else:
            result = assistant.chat(user_input)
            print(result)

        print()
