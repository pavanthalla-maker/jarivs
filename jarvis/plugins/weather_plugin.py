"""Weather plugin using OpenWeatherMap."""

from __future__ import annotations

import json
import urllib.request
from typing import Any

from jarvis.config import Config
from jarvis.plugins.base import Plugin


class WeatherPlugin(Plugin):
    name = "weather"
    description = "Get current weather for a city — e.g. weather London"

    def execute(self, args: str) -> str:
        city = args.strip()
        if not city:
            return "Usage: weather <city>"

        config = Config.load()
        if not config.openweather_api_key:
            return (
                "Weather requires an OpenWeatherMap API key.\n"
                "Set OPENWEATHER_API_KEY in your .env file."
            )

        try:
            data = self._fetch(city, config.openweather_api_key)
            desc = data["weather"][0]["description"].capitalize()
            temp = data["main"]["temp"]
            feels = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            return (
                f"Weather in {data['name']}:\n"
                f"  {desc}\n"
                f"  Temperature: {temp}°C (feels like {feels}°C)\n"
                f"  Humidity: {humidity}%"
            )
        except Exception as exc:  # noqa: BLE001
            return f"Could not fetch weather: {exc}"

    @staticmethod
    def _fetch(city: str, api_key: str) -> dict[str, Any]:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={api_key}&units=metric"
        )
        with urllib.request.urlopen(url, timeout=10) as resp:
            return json.loads(resp.read().decode())
