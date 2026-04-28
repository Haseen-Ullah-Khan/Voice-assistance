"""
Task Automation Module
Handles automation of daily tasks like opening applications, reminders, etc.
"""

import os
import subprocess
import webbrowser
import datetime
import time
import json
from pathlib import Path
import psutil


class TaskAutomation:
    def __init__(self):
        """Initialize task automation"""
        self.reminders = []
        self.tasks_log = "tasks_log.json"
        self.load_reminders()
        
        # Common application paths (Windows)
        self.apps = {
            'notepad': 'notepad.exe',
            'calculator': 'calc.exe',
            'paint': 'mspaint.exe',
            'word': 'winword.exe',
            'excel': 'excel.exe',
            'chrome': 'chrome.exe',
            'firefox': 'firefox.exe',
            'spotify': 'spotify.exe',
            'discord': 'discord.exe',
            'teams': 'teams.exe',
            'vlc': 'vlc.exe',
        }
    
    def open_application(self, app_name):
        """
        Open an application
        Args:
            app_name: Name of the application to open
        Returns:
            Success message or error
        """
        app_name = app_name.lower().strip()
        
        if app_name in self.apps:
            try:
                os.startfile(self.apps[app_name])
                return f"Opening {app_name}"
            except Exception as e:
                return f"Could not open {app_name}. {str(e)}"
        else:
            return f"I don't know how to open {app_name}. Try saying the full app name."
    
    def open_website(self, website):
        """
        Open a website in default browser
        Args:
            website: Website URL or search term
        Returns:
            Success message
        """
        website = website.strip()
        
        # Add https:// if not present
        if not website.startswith(('http://', 'https://')):
            if '.' not in website:
                # Search term
                website = f"https://www.google.com/search?q={website}"
            else:
                website = f"https://{website}"
        
        try:
            webbrowser.open(website)
            return f"Opening {website}"
        except Exception as e:
            return f"Could not open website. {str(e)}"
    
    def get_time(self):
        """Get current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"It's currently {current_time}"
    
    def get_date(self):
        """Get current date"""
        current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {current_date}"
    
    def get_weather(self):
        """
        Get current weather (requires internet)
        Returns:
            Weather information
        """
        try:
            import requests
            response = requests.get("https://wttr.in/?format=3", timeout=5)
            if response.status_code == 200:
                return response.text
            else:
                return "Could not fetch weather information"
        except Exception as e:
            return "Could not fetch weather. Make sure you have an internet connection."
    
    def set_reminder(self, task, hours=0, minutes=5):
        """
        Set a reminder
        Args:
            task: Task description
            hours: Hours until reminder
            minutes: Minutes until reminder
        Returns:
            Confirmation message
        """
        reminder_time = datetime.datetime.now() + datetime.timedelta(hours=hours, minutes=minutes)
        reminder = {
            'task': task,
            'time': reminder_time.isoformat()
        }
        self.reminders.append(reminder)
        self.save_reminders()
        
        time_str = reminder_time.strftime("%I:%M %p")
        return f"Reminder set for {task} at {time_str}"
    
    def save_reminders(self):
        """Save reminders to file"""
        try:
            with open(self.tasks_log, 'w') as f:
                json.dump(self.reminders, f)
        except Exception as e:
            print(f"Could not save reminders: {e}")
    
    def load_reminders(self):
        """Load reminders from file"""
        try:
            if Path(self.tasks_log).exists():
                with open(self.tasks_log, 'r') as f:
                    self.reminders = json.load(f)
        except Exception as e:
            print(f"Could not load reminders: {e}")
            self.reminders = []
    
    def check_reminders(self):
        """Check if any reminders are due"""
        current_time = datetime.datetime.now()
        due_reminders = []
        
        for reminder in self.reminders[:]:
            reminder_time = datetime.datetime.fromisoformat(reminder['time'])
            if current_time >= reminder_time:
                due_reminders.append(reminder['task'])
                self.reminders.remove(reminder)
        
        self.save_reminders()
        return due_reminders
    
    def create_note(self, content):
        """
        Create a text note
        Args:
            content: Note content
        Returns:
            Success message
        """
        try:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"note_{timestamp}.txt"
            with open(filename, 'w') as f:
                f.write(content)
            return f"Note created: {filename}"
        except Exception as e:
            return f"Could not create note. {str(e)}"
    
    def get_system_info(self):
        """Get system information"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            return f"CPU: {cpu_percent}%, Memory: {memory.percent}% used"
        except Exception as e:
            return f"Could not get system info. {str(e)}"
    
    def play_music(self, song=None):
        """
        Play music (if Spotify is installed)
        Args:
            song: Song name or playlist
        Returns:
            Status message
        """
        try:
            os.startfile(self.apps['spotify'])
            return "Opening Spotify"
        except Exception as e:
            return "Could not open Spotify. Make sure it's installed."
    
    def search_information(self, query):
        """
        Search for information online
        Args:
            query: Search query
        Returns:
            Status message
        """
        try:
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            return f"Searching for {query}"
        except Exception as e:
            return f"Could not perform search. {str(e)}"
    
    def list_open_apps(self):
        """List all open applications"""
        try:
            processes = []
            for proc in psutil.process_iter(['name']):
                processes.append(proc.info['name'])
            return f"You have {len(processes)} processes running"
        except Exception as e:
            return f"Could not list applications. {str(e)}"
