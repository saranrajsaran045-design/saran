# Voice Assistant

Your personal AI assistant that runs on your Windows laptop. Control files, apps, and more with your voice!

## Features

- **Voice Control** - Say commands naturally, always listening for your wake word
- **File Management** - Create, delete, search, and organize files
- **System Control** - Open/close apps, volume, shutdown, lock screen
- **Notes & Todos** - Keep track of reminders and tasks
- **Web Search** - Search the web, check weather
- **Web Dashboard** - Visual UI at http://localhost:5000

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the assistant:
```bash
python main.py
```

3. Open the web dashboard: http://localhost:5000

## Voice Commands

Say **"hey assistant"** to activate, then:

### Files
- "list files"
- "create folder called Projects"
- "delete folder [name]"
- "search for [query]"

### System
- "open notepad"
- "close calculator"
- "volume up"
- "shutdown computer"
- "lock computer"

### Todos
- "add todo buy groceries"
- "show todos"
- "complete buy groceries"

### Notes
- "add note remember to call mom"
- "show notes"

### Web
- "search for [query]"
- "what's the weather"
- "open youtube"

### Media
- "play"
- "pause"
- "next track"
- "previous track"

## Web Dashboard

The dashboard provides:
- Manual command input
- Quick action buttons
- Todo and note management
- System status
- Command history

## Project Structure

```
voice_assistant/
├── main.py              # Entry point
├── assistant.py         # Voice recognition
├── brain/
│   └── commands.py     # Command parser
├── skills/
│   ├── files.py        # File operations
│   ├── system.py        # System control
│   ├── notes.py        # Notes storage
│   ├── todos.py        # Todo storage
│   ├── web.py          # Web search
│   └── media.py        # Media controls
├── audio/
│   └── tts.py          # Text-to-speech
├── ui/
│   ├── app.py           # Flask web server
│   └── templates/
│       └── index.html   # Dashboard
├── data/                # Notes and todos storage
└── config.json          # Settings
```

## Requirements

- Python 3.8+
- Windows OS (for system control features)
- Microphone (for voice features)

## Configuration

Edit `config.json` to customize:
- Wake word
- Voice rate and volume
- Web UI port
