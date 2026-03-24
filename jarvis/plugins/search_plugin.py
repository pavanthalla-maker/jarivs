"""Web search plugin using DuckDuckGo."""

from __future__ import annotations

import urllib.parse

from jarvis.plugins.base import Plugin


class SearchPlugin(Plugin):
    name = "search"
    description = "Open a DuckDuckGo search in the browser"

    def execute(self, args: str) -> str:
        if not args.strip():
            return "Usage: search <query>"
        query = urllib.parse.quote_plus(args.strip())
        url = f"https://duckduckgo.com/?q={query}"
        return f"Search URL: {url}"
