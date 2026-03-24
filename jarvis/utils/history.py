"""Command history tracking."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class HistoryEntry:
    command: str
    timestamp: datetime = field(default_factory=datetime.now)


class History:
    def __init__(self, max_size: int = 100) -> None:
        self._entries: list[HistoryEntry] = []
        self._max_size = max_size

    def add(self, command: str) -> None:
        self._entries.append(HistoryEntry(command=command))
        if len(self._entries) > self._max_size:
            self._entries.pop(0)

    def show(self, n: int | None = None) -> str:
        entries = self._entries[-(n or len(self._entries)) :]
        if not entries:
            return "No command history yet."
        lines = ["Command history:", ""]
        for i, entry in enumerate(entries, 1):
            ts = entry.timestamp.strftime("%H:%M:%S")
            lines.append(f"  {i:>3}. [{ts}] {entry.command}")
        return "\n".join(lines)

    def clear(self) -> None:
        self._entries.clear()
