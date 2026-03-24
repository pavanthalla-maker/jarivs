"""Time and date plugin."""

from __future__ import annotations

from datetime import datetime

from jarvis.plugins.base import Plugin


class TimePlugin(Plugin):
    name = "time"
    description = "Show the current date and time"

    def execute(self, args: str) -> str:
        now = datetime.now()
        return now.strftime("%A, %B %d, %Y — %I:%M:%S %p")
