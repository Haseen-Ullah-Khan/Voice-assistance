# Voice Task Assistant

A comprehensive voice-activated assistant that automates daily tasks using Python.

## Features

✨ **Voice Control**
- Speech recognition to understand commands
- Text-to-speech responses
- Natural language processing

🤖 **Task Automation**
- Open applications
- Search the web
- Set reminders
- Create notes
- Check system information
- Get weather information
- Get current time and date
- Play music

## Installation

### Prerequisites
- Python 3.7+
- Microphone connected to your computer
- Internet connection (for weather, web search, speech recognition)

### Step 1: Install Dependencies

```bash
cd Voice_Assistant
pip install -r requirements.txt
```

### Step 2: Install PyAudio (if needed)

**On Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**On macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**On Linux:**
```bash
sudo apt-get install portaudio19-dev
pip install pyaudio
```

## Usage

Run the assistant:

```bash
python main_assistant.py
```

Once started, the assistant will listen for commands. Here are some examples:

### Time & Date
- "What time is it?"
- "What's today's date?"

### Open Applications
- "Open notepad"
- "Open calculator"
- "Open Chrome"
- "Open Spotify"

### Web Commands
- "Search python tutorial"
- "Go to google.com"
- "Visit github.com"

### Reminders
- "Remind me to study in 30 minutes"
- "Remind me to call mom in 2 hours"
- "Remind me to drink water in 15 minutes"

### Notes
- "Create note my important task"
- "Note that I need to buy groceries"

### System
- "What's the system info?"
- "List open applications"

### Other Commands
- "What's the weather?"
- "Play music"
- "Help" - Show all available commands
- "Exit" or "Goodbye" - Shutdown assistant

## Project Structure

```
Voice_Assistant/
├── main_assistant.py          # Main entry point
├── voice_recognition_module.py # Voice input/output
├── task_automation.py          # Task automation logic
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Customization

### Add New Applications
Edit `task_automation.py` in the `self.apps` dictionary to add new applications:

```python
self.apps = {
    'myapp': 'myapp.exe',
    # Add more here
}
```

### Add New Commands
Edit the `process_command()` method in `main_assistant.py` to add new voice commands.

### Adjust Voice Settings
In `voice_recognition_module.py`, modify:
- `rate`: Speech speed (50-300)
- `volume`: Volume level (0.0-1.0)

## Troubleshooting

### "PyAudio not found" error
Install PyAudio using the platform-specific instructions above.

### "Microphone not detected"
- Check your microphone connection
- Go to Settings > Sound and ensure your microphone is recognized
- Try running as administrator

### Poor speech recognition
- Speak clearly and at normal pace
- Reduce background noise
- Move closer to the microphone
- Ensure internet connection is stable

### Application won't open
- Check that the application is installed
- Use the correct application name
- Add the full path to `task_automation.py` if needed

## Advanced Features

### Reminder Persistence
Reminders are saved to `tasks_log.json` and loaded on startup.

### Background Monitoring
The assistant monitors reminders in the background and notifies when they're due.

### System Information
Get real-time CPU and memory usage information.

## Future Enhancements

Possible improvements:
- Email integration
- Calendar management
- Smart home control
- News updates
- Todo list management
- Voice-activated typing
- Multiple language support
- Machine learning for command improvements

## License

Free to use and modify for personal use.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Ensure all dependencies are installed
3. Test your microphone separately
4. Check internet connection
