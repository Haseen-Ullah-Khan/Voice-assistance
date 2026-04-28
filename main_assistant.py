"""
Main Voice Assistant Script
Main program that integrates voice recognition and task automation
"""

import sys
import time
import threading
from voice_recognition_module import VoiceAssistant
from task_automation import TaskAutomation


class VoiceTaskAssistant:
    def __init__(self):
        """Initialize the voice task assistant"""
        self.voice = VoiceAssistant()
        self.tasks = TaskAutomation()
        self.running = True
        self.reminder_thread = None
        
    def process_command(self, command):
        """
        Process voice commands and execute tasks
        Args:
            command: Voice command text
        Returns:
            Response message
        """
        command = command.lower().strip()
        
        if not command:
            return ""
        
        # Greeting commands
        if any(word in command for word in ['hello', 'hi', 'hey', 'wake up']):
            return "Hello! I'm your voice assistant. How can I help you today?"
        
        # Exit commands
        if any(word in command for word in ['exit', 'quit', 'goodbye', 'bye', 'stop listening']):
            return self.shutdown()
        
        # Help commands
        if any(word in command for word in ['help', 'what can you do', 'commands']):
            return self.show_help()
        
        # Time and date commands
        if 'time' in command:
            return self.tasks.get_time()
        if 'date' in command:
            return self.tasks.get_date()
        
        # Weather commands
        if 'weather' in command:
            return self.tasks.get_weather()
        
        # Open application commands
        if 'open' in command:
            app_name = command.replace('open', '').strip()
            return self.tasks.open_application(app_name)
        
        # Website commands
        if any(word in command for word in ['search', 'google', 'visit', 'go to', 'open website']):
            if 'search' in command:
                query = command.replace('search', '').strip()
            elif 'google' in command:
                query = command.replace('google', '').strip()
            elif 'visit' in command:
                query = command.replace('visit', '').strip()
            elif 'go to' in command:
                query = command.replace('go to', '').strip()
            else:
                query = command.replace('open website', '').strip()
            return self.tasks.open_website(query)
        
        # Reminder commands
        if 'remind' in command or 'reminder' in command:
            if 'in' in command:
                try:
                    # Parse "remind me to [task] in [time]"
                    if 'remind me to' in command:
                        remaining = command.replace('remind me to', '').strip()
                    else:
                        remaining = command.replace('reminder', '').strip()
                    
                    if ' in ' in remaining:
                        task, time_str = remaining.split(' in ', 1)
                        task = task.strip()
                        
                        # Parse time
                        hours, minutes = 0, 5
                        if 'hour' in time_str:
                            hours = int(''.join(filter(str.isdigit, time_str.split('hour')[0]))) or 1
                        if 'minute' in time_str:
                            minutes = int(''.join(filter(str.isdigit, time_str.split('minute')[0]))) or 5
                        
                        return self.tasks.set_reminder(task, hours, minutes)
                except:
                    pass
            return "I can set reminders. Try saying: 'Remind me to [task] in [time]'"
        
        # Note creation commands
        if 'note' in command or 'create note' in command:
            content = command.replace('note', '').replace('create note', '').strip()
            if content:
                return self.tasks.create_note(content)
            return "What would you like me to note down?"
        
        # Music commands
        if 'music' in command or 'spotify' in command or 'play' in command:
            song = command.replace('play', '').replace('music', '').replace('spotify', '').strip()
            return self.tasks.play_music(song)
        
        # System info commands
        if 'system' in command or 'cpu' in command or 'memory' in command:
            return self.tasks.get_system_info()
        
        # List open apps
        if 'open apps' in command or 'running' in command:
            return self.tasks.list_open_apps()
        
        # Default response
        return f"I'm not sure how to help with that. Try saying 'help' for available commands."
    
    def show_help(self):
        """Display available commands"""
        help_text = """
        Here are some things I can do:
        
        TIME & DATE:
        - 'What time is it?'
        - 'What's today's date?'
        
        APPLICATIONS:
        - 'Open notepad'
        - 'Open calculator'
        - 'Open chrome'
        
        WEB:
        - 'Search python tutorial'
        - 'Go to google.com'
        - 'Visit github.com'
        
        REMINDERS:
        - 'Remind me to study in 30 minutes'
        - 'Remind me to call mom in 2 hours'
        
        NOTES:
        - 'Create note my important task'
        
        SYSTEM:
        - 'What's the system info?'
        - 'List open applications'
        
        MUSIC:
        - 'Play music'
        - 'Open Spotify'
        
        OTHER:
        - 'What's the weather?'
        - 'Help'
        - 'Exit' or 'Goodbye'
        """
        return help_text
    
    def check_reminders_loop(self):
        """Background loop to check reminders"""
        while self.running:
            due_reminders = self.tasks.check_reminders()
            for reminder in due_reminders:
                self.voice.speak(f"Reminder: {reminder}")
            time.sleep(10)  # Check every 10 seconds
    
    def start_reminder_monitor(self):
        """Start background reminder monitoring"""
        self.reminder_thread = threading.Thread(target=self.check_reminders_loop, daemon=True)
        self.reminder_thread.start()
    
    def shutdown(self):
        """Shutdown the assistant"""
        self.running = False
        return "Goodbye! Your assistant is shutting down."
    
    def run(self):
        """Main loop - run the voice assistant"""
        self.voice.speak("Voice Assistant activated. Say 'help' for available commands.")
        self.start_reminder_monitor()
        
        print("\n" + "="*50)
        print("VOICE ASSISTANT STARTED")
        print("Say 'help' for available commands")
        print("Say 'goodbye' to exit")
        print("="*50 + "\n")
        
        while self.running:
            try:
                # Listen for command
                command = self.voice.listen(timeout=5, phrase_time_limit=10)
                
                if command:
                    # Process and respond
                    response = self.process_command(command)
                    if response:
                        self.voice.speak(response)
                
            except KeyboardInterrupt:
                self.voice.speak("Shutting down. Goodbye!")
                self.shutdown()
                break
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(1)


def main():
    """Entry point"""
    try:
        assistant = VoiceTaskAssistant()
        assistant.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
