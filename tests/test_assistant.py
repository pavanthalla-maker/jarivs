"""Tests for the AI assistant module."""

from jarvis.assistant import Assistant
from jarvis.config import Config


def test_assistant_no_key():
    config = Config(openai_api_key="")
    assistant = Assistant(config)
    assert not assistant.available
    result = assistant.chat("Hello")
    assert "API key" in result or "openai" in result.lower()


def test_assistant_reset():
    config = Config(openai_api_key="")
    assistant = Assistant(config)
    assistant.reset()
    assert len(assistant._messages) == 1
    assert assistant._messages[0]["role"] == "system"
