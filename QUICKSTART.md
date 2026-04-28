# QUICK START GUIDE

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
Open command prompt and run:
```bash
pip install -r requirements.txt
```

On Windows, if you get PyAudio errors, run:
```bash
pip install pipwin
pipwin install pyaudio
```

### Step 2: Test Your Setup
```bash
python test_assistant.py
```

### Step 3: Start Using!

**Option A: Voice Mode (Live Voice Commands)**
```bash
python main_assistant.py
```
or simply double-click `run_assistant.bat`

**Option B: Demo Mode (Text Commands)**
```bash
python advanced_assistant.py
```
Then choose "Demo Mode" from the menu

### Step 4: Try These Commands

Once running, try saying:
- "What time is it?"
- "Open notepad"
- "Search python tutorial"
- "Remind me to study in 30 minutes"
- "What's the weather?"
- "Help" - for full list of commands

---

## 📋 Commands Cheat Sheet

| Category | Commands |
|----------|----------|
| **Time** | "What time is it?" / "What's today's date?" |
| **Apps** | "Open notepad" / "Open calculator" / "Open chrome" |
| **Web** | "Search python" / "Go to google.com" / "Visit github.com" |
| **Reminders** | "Remind me to study in 30 minutes" |
| **Notes** | "Create note my important task" |
| **System** | "System info" / "What's the CPU usage?" |
| **Music** | "Play music" / "Open Spotify" |
| **Help** | "Help" / "What can you do?" |
| **Exit** | "Goodbye" / "Exit" |

---

## 🔧 Troubleshooting

### Problem: "Microphone not found"
- Check microphone connection
- Go to Settings > Sound and select your mic
- Try running as Administrator

### Problem: "Couldn't understand that"
- Speak clearly
- Reduce background noise
- Move closer to microphone

### Problem: "PyAudio error"
- Windows: `pip install pipwin` then `pipwin install pyaudio`
- macOS: `brew install portaudio` then `pip install pyaudio`
- Linux: `sudo apt-get install portaudio19-dev` then `pip install pyaudio`

### Problem: Application won't open
- Check the app is installed
- Use the exact app name
- Edit `task_automation.py` to add custom paths

---

## 📁 Project Structure

```
Voice_Assistant/
├── main_assistant.py          ← Run this to start
├── advanced_assistant.py       ← Run this for menu
├── test_assistant.py           ← Test everything
├── setup.py                    ← Run setup
├── run_assistant.bat           ← Windows shortcut
├── requirements.txt            ← Dependencies
├── config.py                   ← Settings
├── voice_recognition_module.py ← Voice I/O
├── task_automation.py          ← Task automation
├── utils.py                    ← Utilities
└── README.md                   ← Full documentation
```

---

## 💡 Tips

1. **First Run?** Run `python setup.py` for guided setup
2. **Text Mode?** Run `python advanced_assistant.py` and choose Demo Mode
3. **Running Slow?** Close other apps to free up resources
4. **Want to Add Commands?** Edit `process_command()` in `main_assistant.py`
5. **Customize Apps?** Edit the `self.apps` dictionary in `task_automation.py`

---

## 🎯 Common Tasks

### Add a new application
Edit `task_automation.py`:
```python
self.apps['myapp'] = 'myapp.exe'
```

### Add a custom command
Edit `process_command()` in `main_assistant.py`:
```python
if 'my command' in command:
    return "Response here"
```

### Adjust voice speed
Edit `voice_recognition_module.py`:
```python
self.speaker.setProperty('rate', 200)  # Higher = faster
```

### Adjust volume
Edit `voice_recognition_module.py`:
```python
self.speaker.setProperty('volume', 1.0)  # 0.0 to 1.0
```

---

## 🌟 Features You Can Use

✅ Speech recognition (understand voice)  
✅ Text-to-speech (speak responses)  
✅ Open applications  
✅ Web browsing  
✅ Search the internet  
✅ Set reminders  
✅ Create notes  
✅ Check system info  
✅ Get weather  
✅ Control music  

---

## ⚡ Pro Tips

- **Night Mode**: Use text mode (`python advanced_assistant.py`) for silent testing
- **Batch Commands**: Create a batch file for common tasks
- **Reminders**: Runs in background, keeps working even if you minimize window
- **Customization**: All features are customizable in `config.py`
- **Logging**: Check `assistant_log.txt` for command history

---

## 🔗 Resources

- Speech Recognition: https://github.com/Uberi/speech_recognition
- Text-to-Speech: https://pyttsx3.readthedocs.io/
- Python Documentation: https://docs.python.org/

---

## 🎓 Next Steps

1. Run the assistant in Demo Mode first
2. Try a few commands
3. Read the full README.md
4. Customize it for your needs
5. Explore the code and add features!

Enjoy your Voice Assistant! 🎉
