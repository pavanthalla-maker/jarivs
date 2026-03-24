"""Help plugin — lists all available commands."""

from __future__ import annotations

import jarvis.plugins as plugin_registry
from jarvis.plugins.base import Plugin


class HelpPlugin(Plugin):
    name = "help"
    description = "Show all available commands"

    def execute(self, args: str) -> str:
        plugins = plugin_registry.get_plugins()
        if not plugins:
            return "No commands available."
        lines = ["Available commands:", ""]
        max_name = max(len(p.name) for p in plugins.values())
        for p in sorted(plugins.values(), key=lambda p: p.name):
            lines.append(f"  {p.name:<{max_name}}  — {p.description}")
        lines.append("")
        lines.append("Anything else is sent to the AI assistant for a response.")
        return "\n".join(lines)
