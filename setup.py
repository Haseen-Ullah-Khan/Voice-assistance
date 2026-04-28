"""
Setup and Installation Script for Voice Assistant
Run this script to set up your voice assistant
"""

import os
import sys
import subprocess
import platform


def print_header(text):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)


def print_info(text):
    """Print info message"""
    print(f"ℹ️  {text}")


def print_success(text):
    """Print success message"""
    print(f"✓ {text}")


def print_error(text):
    """Print error message"""
    print(f"✗ {text}")


def check_python_version():
    """Check if Python version is 3.7+"""
    print_info(f"Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print_success(f"Python {version.major}.{version.minor}.{version.micro} detected")
        return True
    else:
        print_error(f"Python 3.7+ required, but {version.major}.{version.minor} found")
        return False


def install_dependencies():
    """Install required packages"""
    print_header("Installing Dependencies")
    
    try:
        print_info("Installing packages from requirements.txt...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print_success("Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install dependencies: {e}")
        return False


def install_pyaudio():
    """Install PyAudio with platform-specific instructions"""
    print_header("Installing PyAudio")
    
    system = platform.system()
    
    if system == "Windows":
        print_info("Installing PyAudio for Windows...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pipwin"])
            subprocess.check_call(["pipwin", "install", "pyaudio"])
            print_success("PyAudio installed successfully")
            return True
        except:
            print_error("Failed to install PyAudio via pipwin")
            print_info("Alternative: Install from https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio")
            return False
    
    elif system == "Darwin":  # macOS
        print_info("Installing PyAudio for macOS...")
        print_info("First, installing portaudio via Homebrew...")
        try:
            subprocess.check_call(["brew", "install", "portaudio"])
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyaudio"])
            print_success("PyAudio installed successfully")
            return True
        except:
            print_error("Failed to install PyAudio")
            return False
    
    elif system == "Linux":
        print_info("Installing PyAudio for Linux...")
        print_info("Installing portaudio development files...")
        try:
            subprocess.check_call(["sudo", "apt-get", "install", "portaudio19-dev"])
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyaudio"])
            print_success("PyAudio installed successfully")
            return True
        except:
            print_error("Failed to install PyAudio")
            return False


def test_microphone():
    """Test microphone connection"""
    print_header("Testing Microphone")
    
    try:
        import speech_recognition as sr
        
        print_info("Attempting to detect microphone...")
        with sr.Microphone() as source:
            print_success("Microphone detected and accessible")
            return True
    except Exception as e:
        print_error(f"Microphone error: {e}")
        print_info("Troubleshooting: Check microphone connection and permissions")
        return False


def test_tts():
    """Test text-to-speech"""
    print_header("Testing Text-to-Speech")
    
    try:
        import pyttsx3
        
        print_info("Testing speech synthesis...")
        engine = pyttsx3.init()
        engine.say("Voice assistant is ready")
        engine.runAndWait()
        print_success("Text-to-speech working correctly")
        return True
    except Exception as e:
        print_error(f"Text-to-speech error: {e}")
        return False


def run_quick_test():
    """Run a quick test of the assistant"""
    print_header("Quick Test")
    
    try:
        print_info("Would you like to run a quick voice test? (y/n)")
        response = input("> ").lower().strip()
        
        if response == 'y':
            print_info("Say 'hello' when prompted...")
            from voice_recognition_module import VoiceAssistant
            
            voice = VoiceAssistant()
            voice.speak("Say something to test")
            command = voice.listen(timeout=5)
            
            if command:
                print_success(f"Heard: {command}")
            else:
                print_error("Could not hear anything")
        
        return True
    except Exception as e:
        print_error(f"Test error: {e}")
        return False


def main():
    """Run setup"""
    print_header("VOICE ASSISTANT SETUP")
    
    # Check Python version
    if not check_python_version():
        print_error("Setup cannot continue")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print_error("Setup cannot continue")
        sys.exit(1)
    
    # Install PyAudio
    install_pyaudio()
    
    # Test components
    test_microphone()
    test_tts()
    
    # Quick test
    try:
        run_quick_test()
    except:
        pass
    
    # Completion
    print_header("Setup Complete!")
    print_success("Your Voice Assistant is ready to use")
    print_info("Run 'python main_assistant.py' to start the assistant")
    print_info("Say 'help' for available commands")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user")
    except Exception as e:
        print_error(f"Setup failed: {e}")
        sys.exit(1)
