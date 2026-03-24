"""Base class for all Jarvis plugins."""

from __future__ import annotations

from abc import ABC, abstractmethod

import jarvis.plugins as plugin_registry


class Plugin(ABC):
    """Every plugin must subclass this and define *name* and *description*."""

    name: str = ""
    description: str = ""

    def __init_subclass__(cls, **kwargs: object) -> None:
        super().__init_subclass__(**kwargs)
        if cls.name:
            plugin_registry.register(cls())

    @abstractmethod
    def execute(self, args: str) -> str:
        """Run the plugin with the given argument string and return a response."""
