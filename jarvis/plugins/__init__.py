"""Plugin discovery and registration."""

from __future__ import annotations

import importlib
import pkgutil
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from jarvis.plugins.base import Plugin

_registry: dict[str, Plugin] = {}


def discover_plugins() -> dict[str, Plugin]:
    """Import all plugin modules in this package and return the registry."""
    package = importlib.import_module("jarvis.plugins")
    for _importer, modname, _ispkg in pkgutil.iter_modules(package.__path__):
        if modname == "base":
            continue
        importlib.import_module(f"jarvis.plugins.{modname}")
    return _registry


def register(plugin: Plugin) -> None:
    _registry[plugin.name.lower()] = plugin


def get_plugins() -> dict[str, Plugin]:
    return _registry
