"""
Configuration file for Voice Assistant
Customize your assistant settings here
"""

import os

# ==================== VOICE SETTINGS ====================
VOICE_SETTINGS = {
    'rate': 150,           # Speech speed (50-300, lower = slower)
    'volume': 0.9,         # Volume level (0.0-1.0)
    'language': 'en-US',   # Language code
}

# ==================== MICROPHONE SETTINGS ====================
MICROPHONE_SETTINGS = {
    'timeout': 5,              # Seconds to wait for speech
    'phrase_time_limit': 10,   # Max seconds for a phrase
    'ambient_noise_duration': 0.5,  # Duration to calibrate noise
}

# ==================== REMINDER SETTINGS ====================
REMINDER_SETTINGS = {
    'check_interval': 10,      # Seconds between checking reminders
    'sound_alert': True,       # Play sound for reminders
}

# ==================== APPLICATION PATHS ====================
# Add or modify application paths here
APPLICATIONS = {
    # Default Windows Applications
    'notepad': 'notepad.exe',
    'calculator': 'calc.exe',
    'paint': 'mspaint.exe',
    'word': 'winword.exe',
    'excel': 'excel.exe',
    'powerpoint': 'powerpnt.exe',
    'chrome': 'chrome.exe',
    'firefox': 'firefox.exe',
    'edge': 'msedge.exe',
    'spotify': 'spotify.exe',
    'discord': 'discord.exe',
    'teams': 'teams.exe',
    'vlc': 'vlc.exe',
    'vscode': 'code.exe',
    'sublime': 'sublime_text.exe',
    
    # Add your custom applications below
    # 'myapp': 'myapp.exe',
}

# ==================== ENABLED FEATURES ====================
FEATURES = {
    'voice_input': True,
    'text_to_speech': True,
    'reminders': True,
    'web_search': True,
    'weather': True,
    'system_info': True,
    'note_taking': True,
    'music_control': True,
}

# ==================== CUSTOM VOICE COMMANDS ====================
# Add custom command patterns here
CUSTOM_COMMANDS = {
    'good morning': "Good morning! Hope you have a great day!",
    'thank you': "You're welcome!",
    'who are you': "I'm your personal voice assistant.",
}

# ==================== LOG SETTINGS ====================
LOGGING = {
    'enable_logging': True,
    'log_file': 'assistant_log.txt',
    'log_commands': True,
    'log_level': 'INFO',  # DEBUG, INFO, WARNING, ERROR
}

# ==================== HOTWORD SETTINGS ====================
# Set a hotword to activate the assistant
HOTWORD_SETTINGS = {
    'enabled': False,
    'hotword': 'assistant',
    'sensitivity': 0.5,
}

# ==================== API SETTINGS ====================
# Add API keys here for enhanced features
API_KEYS = {
    'weather_api': '',  # Optional: OpenWeatherMap API key
    'news_api': '',     # Optional: NewsAPI key
}

# ==================== SYSTEM SETTINGS ====================
SYSTEM = {
    'debug_mode': False,
    'auto_start': False,
    'keep_running': True,
}
