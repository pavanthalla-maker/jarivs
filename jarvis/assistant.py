"""AI assistant powered by OpenAI."""

from __future__ import annotations

from jarvis.config import Config

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None  # type: ignore[assignment,misc]


SYSTEM_PROMPT = (
    "You are Jarvis, a helpful and concise AI assistant. "
    "Respond clearly and directly. Keep answers brief unless the user asks for detail."
)


class Assistant:
    """Conversational AI wrapper around OpenAI's chat API."""

    def __init__(self, config: Config) -> None:
        self._config = config
        self._messages: list[dict[str, str]] = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]
        self._client: OpenAI | None = None
        if config.openai_api_key and OpenAI is not None:
            self._client = OpenAI(api_key=config.openai_api_key)

    @property
    def available(self) -> bool:
        return self._client is not None

    def chat(self, user_message: str) -> str:
        if not self.available:
            return (
                "AI features require the openai package and a valid OPENAI_API_KEY.\n"
                "Install with: pip install openai\n"
                "Then set OPENAI_API_KEY in your .env file."
            )

        self._messages.append({"role": "user", "content": user_message})
        try:
            response = self._client.chat.completions.create(  # type: ignore[union-attr]
                model=self._config.model,
                messages=self._messages,
            )
            reply = response.choices[0].message.content or ""
            self._messages.append({"role": "assistant", "content": reply})
            return reply
        except Exception as exc:  # noqa: BLE001
            self._messages.pop()
            return f"AI error: {exc}"

    def reset(self) -> None:
        self._messages = [{"role": "system", "content": SYSTEM_PROMPT}]
