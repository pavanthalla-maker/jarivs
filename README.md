# Jarvis

A modular AI assistant built in Python with a plugin-based command system.

## Features

- **Conversational AI** — Chat with Jarvis using natural language powered by OpenAI
- **Plugin System** — Easily extend functionality by adding new command plugins
- **Built-in Commands** — Time, weather, web search, system info, calculations, and more
- **CLI Interface** — Clean, interactive terminal interface

## Quick Start

### Prerequisites

- Python 3.10+
- An OpenAI API key (optional, for AI chat features)

### Installation

```bash
# Clone the repository
git clone https://github.com/pavanthalla-maker/jarivs.git
cd jarivs

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Copy the example environment file and add your API keys:

```bash
cp .env.example .env
```

Edit `.env` and set your `OPENAI_API_KEY` if you want AI chat capabilities.

### Running Jarvis

```bash
python -m jarvis
```

Or run directly:

```bash
python -m jarvis.main
```

## Built-in Commands

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `time` | Get the current date and time |
| `calc <expression>` | Evaluate a math expression |
| `weather <city>` | Get weather for a city (requires API key) |
| `search <query>` | Search the web |
| `system` | Show system information |
| `history` | Show command history |
| `clear` | Clear the screen |
| `exit` / `quit` | Exit Jarvis |

Any input that doesn't match a command is sent to the AI for a conversational response (requires OpenAI API key).

## Project Structure

```
jarvis/
├── __init__.py
├── __main__.py        # Entry point
├── main.py            # Application bootstrap
├── cli.py             # Interactive CLI interface
├── config.py          # Configuration management
├── assistant.py       # AI assistant integration
├── plugins/
│   ├── __init__.py
│   ├── base.py        # Base plugin class
│   ├── time_plugin.py
│   ├── calc_plugin.py
│   ├── search_plugin.py
│   ├── system_plugin.py
│   └── weather_plugin.py
└── utils/
    ├── __init__.py
    └── history.py     # Command history
```

## Adding a Custom Plugin

Create a new file in `jarvis/plugins/`:

```python
from jarvis.plugins.base import Plugin

class MyPlugin(Plugin):
    name = "mycommand"
    description = "Description of what it does"

    def execute(self, args: str) -> str:
        return f"Result for: {args}"
```

The plugin is automatically discovered and registered on startup.

## Development

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
pytest

# Run linter
ruff check .

# Format code
ruff format .
```

## License

MIT
