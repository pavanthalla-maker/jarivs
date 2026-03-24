"""Configuration management for Jarvis."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv


@dataclass
class Config:
    """Application configuration loaded from environment variables."""

    openai_api_key: str = ""
    openweather_api_key: str = ""
    assistant_name: str = "Jarvis"
    model: str = "gpt-4o-mini"
    history_file: Path = field(default_factory=lambda: Path.home() / ".jarvis_history")

    @classmethod
    def load(cls) -> Config:
        load_dotenv()
        return cls(
            openai_api_key=os.getenv("OPENAI_API_KEY", ""),
            openweather_api_key=os.getenv("OPENWEATHER_API_KEY", ""),
            assistant_name=os.getenv("JARVIS_NAME", "Jarvis"),
            model=os.getenv("JARVIS_MODEL", "gpt-4o-mini"),
        )
