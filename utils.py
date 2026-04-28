"""
Utility module for logging and debugging
"""

import logging
import datetime
from pathlib import Path
from config import LOGGING


class AssistantLogger:
    """Logger for the voice assistant"""
    
    def __init__(self, log_file=None):
        """Initialize logger"""
        self.log_file = log_file or LOGGING.get('log_file', 'assistant_log.txt')
        self.enabled = LOGGING.get('enable_logging', True)
        self.log_commands = LOGGING.get('log_commands', True)
        
        self.setup_logger()
    
    def setup_logger(self):
        """Configure logging"""
        if not self.enabled:
            return
        
        log_level = getattr(logging, LOGGING.get('log_level', 'INFO'))
        
        logging.basicConfig(
            level=log_level,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.log_file),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger('VoiceAssistant')
    
    def log_command(self, user_input, assistant_response):
        """Log a command and response"""
        if not self.enabled or not self.log_commands:
            return
        
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] User: {user_input} | Assistant: {assistant_response}\n"
        
        try:
            with open(self.log_file, 'a') as f:
                f.write(log_entry)
        except Exception as e:
            print(f"Error logging command: {e}")
    
    def log_error(self, error):
        """Log an error"""
        if self.enabled:
            self.logger.error(str(error))
    
    def log_info(self, info):
        """Log info"""
        if self.enabled:
            self.logger.info(str(info))
    
    def log_debug(self, debug):
        """Log debug info"""
        if self.enabled:
            self.logger.debug(str(debug))


class SystemMonitor:
    """Monitor system resources"""
    
    @staticmethod
    def get_performance_stats():
        """Get current system performance"""
        try:
            import psutil
            
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            return {
                'cpu': cpu_percent,
                'memory_percent': memory.percent,
                'memory_used': memory.used / (1024**3),  # GB
                'memory_total': memory.total / (1024**3),  # GB
                'disk_percent': disk.percent,
                'disk_free': disk.free / (1024**3),  # GB
            }
        except Exception as e:
            return {'error': str(e)}
    
    @staticmethod
    def is_low_on_memory(threshold=80):
        """Check if system is low on memory"""
        try:
            import psutil
            return psutil.virtual_memory().percent > threshold
        except:
            return False
    
    @staticmethod
    def get_running_process_count():
        """Get number of running processes"""
        try:
            import psutil
            return len(psutil.pids())
        except:
            return 0


def format_response(text, max_length=150):
    """Format response text for display"""
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text


def clean_input(text):
    """Clean and normalize input text"""
    return text.lower().strip().replace('  ', ' ')


def validate_command(command):
    """Validate if command is valid"""
    if not command or len(command) == 0:
        return False
    
    if len(command) > 500:
        return False
    
    return True
