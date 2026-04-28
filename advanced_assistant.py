"""
Advanced Voice Assistant with Enhanced Features
This script demonstrates advanced usage of the voice assistant
"""

from voice_recognition_module import VoiceAssistant
from task_automation import TaskAutomation
from main_assistant import VoiceTaskAssistant
from utils import AssistantLogger, SystemMonitor
import time


class AdvancedAssistant(VoiceTaskAssistant):
    """Extended voice assistant with advanced features"""
    
    def __init__(self):
        """Initialize advanced assistant"""
        super().__init__()
        self.logger = AssistantLogger()
        self.monitor = SystemMonitor()
        self.conversation_history = []
    
    def process_advanced_commands(self, command):
        """Process advanced commands"""
        command = command.lower().strip()
        
        # System performance commands
        if 'performance' in command or 'stats' in command:
            stats = self.monitor.get_performance_stats()
            response = f"CPU: {stats.get('cpu', 0):.1f}%, Memory: {stats.get('memory_percent', 0):.1f}%"
            self.logger.log_command(command, response)
            return response
        
        # Conversation history
        if 'history' in command or 'what did i say' in command:
            if self.conversation_history:
                last = self.conversation_history[-1]
                return f"Last command: {last}"
            return "No command history yet"
        
        # Help with details
        if 'detailed help' in command:
            return self.get_detailed_help()
        
        # Default processing
        return self.process_command(command)
    
    def get_detailed_help(self):
        """Get detailed help information"""
        help_text = """
        ADVANCED FEATURES:
        
        SYSTEM MONITORING:
        - 'System performance' - Show CPU and memory usage
        - 'System info' - Detailed system statistics
        
        TASK MANAGEMENT:
        - 'Create note [text]' - Create and save notes
        - 'Remind me to [task] in [time]' - Set reminders
        - 'List reminders' - Show all active reminders
        
        WEB FEATURES:
        - 'Search [query]' - Google search
        - 'Go to [website]' - Open website
        - 'Weather' - Current weather
        
        APPLICATIONS:
        - 'Open [app name]' - Launch applications
        - 'List open apps' - Show running applications
        
        VOICE CONTROL:
        - 'Set volume to [0-100]' - Adjust speaker volume
        - 'Speed up' / 'Slow down' - Adjust speech rate
        
        EXAMPLES:
        - "Open notepad"
        - "Search python tutorials"
        - "Remind me to drink water in 30 minutes"
        - "What's the weather?"
        - "Show system performance"
        """
        return help_text


def demo_mode():
    """Run assistant in demo mode (text-based)"""
    print("\n" + "="*60)
    print("VOICE ASSISTANT - DEMO MODE (Text Input)")
    print("="*60)
    print("\nEnter commands as text (type 'exit' to quit)")
    print("Try: 'open notepad', 'search python', 'remind me to study in 5 minutes'\n")
    
    assistant = AdvancedAssistant()
    
    while True:
        try:
            command = input("You: ").strip()
            
            if not command:
                continue
            
            if command.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                print("Assistant: Goodbye!")
                break
            
            response = assistant.process_advanced_commands(command)
            print(f"Assistant: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\nDemo stopped")
            break
        except Exception as e:
            print(f"Error: {e}\n")


def interactive_tutorial():
    """Interactive tutorial for new users"""
    print("\n" + "="*60)
    print("VOICE ASSISTANT - INTERACTIVE TUTORIAL")
    print("="*60)
    
    tutorials = {
        '1': ('Opening Applications', ['Say: Open notepad', 'Say: Open calculator', 'Say: Open chrome']),
        '2': ('Web Search', ['Say: Search python', 'Say: Go to github.com']),
        '3': ('Reminders', ['Say: Remind me to study in 30 minutes']),
        '4': ('System Info', ['Say: What\'s the system info?']),
        '5': ('Help', ['Say: Help', 'Say: What can you do?']),
    }
    
    while True:
        print("\n\nAvailable Tutorials:")
        for key, (title, _) in tutorials.items():
            print(f"{key}. {title}")
        print("0. Exit")
        
        choice = input("\nChoose tutorial (0-5): ").strip()
        
        if choice == '0':
            break
        
        if choice in tutorials:
            title, examples = tutorials[choice]
            print(f"\n--- {title} ---")
            for example in examples:
                print(f"  {example}")
            input("\nPress Enter to continue...")
        else:
            print("Invalid choice")


def voice_mode():
    """Run assistant in voice mode (interactive)"""
    assistant = AdvancedAssistant()
    assistant.run()


def main():
    """Main menu"""
    print("\n" + "="*60)
    print("VOICE ASSISTANT - MAIN MENU")
    print("="*60)
    
    menu = {
        '1': ('Voice Mode (Live)', voice_mode),
        '2': ('Demo Mode (Text)', demo_mode),
        '3': ('Interactive Tutorial', interactive_tutorial),
        '4': ('Run Tests', lambda: __import__('subprocess').call(['python', 'test_assistant.py'])),
    }
    
    while True:
        print("\n\nSelect an option:")
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("0. Exit")
        
        choice = input("\nYour choice (0-4): ").strip()
        
        if choice == '0':
            print("\nGoodbye!")
            break
        
        if choice in menu:
            try:
                label, func = menu[choice]
                print(f"\n>>> {label}")
                func()
            except Exception as e:
                print(f"Error: {e}")
        else:
            print("Invalid choice")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram terminated")
    except Exception as e:
        print(f"Fatal error: {e}")
