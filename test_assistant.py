"""
Test Script for Voice Assistant
Run this to test all components before using the main assistant
"""

import sys
import importlib


def print_test_header(test_name):
    """Print test header"""
    print(f"\n{'='*50}")
    print(f"TEST: {test_name}")
    print('='*50)


def test_imports():
    """Test if all required modules can be imported"""
    print_test_header("Testing Module Imports")
    
    modules = {
        'speech_recognition': 'SpeechRecognition',
        'pyttsx3': 'pyttsx3',
        'requests': 'requests',
        'psutil': 'psutil',
        'python-dotenv': 'dotenv',
    }
    
    failed = []
    
    for module, package in modules.items():
        try:
            importlib.import_module(package)
            print(f"✓ {module} installed")
        except ImportError:
            print(f"✗ {module} NOT installed")
            failed.append(module)
    
    return len(failed) == 0, failed


def test_microphone():
    """Test microphone access"""
    print_test_header("Testing Microphone Access")
    
    try:
        import speech_recognition as sr
        
        print("Detecting microphone...")
        with sr.Microphone() as source:
            print("✓ Microphone detected and accessible")
            return True
    except Exception as e:
        print(f"✗ Microphone error: {e}")
        print("  Check: microphone connection, permissions, driver")
        return False


def test_tts():
    """Test text-to-speech"""
    print_test_header("Testing Text-to-Speech")
    
    try:
        import pyttsx3
        
        print("Initializing speech engine...")
        engine = pyttsx3.init()
        
        print("Playing test audio...")
        engine.say("Text to speech is working correctly")
        engine.runAndWait()
        
        print("✓ Text-to-speech working")
        return True
    except Exception as e:
        print(f"✗ TTS error: {e}")
        return False


def test_modules():
    """Test local modules"""
    print_test_header("Testing Local Modules")
    
    try:
        from voice_recognition_module import VoiceAssistant
        print("✓ Voice recognition module loaded")
    except Exception as e:
        print(f"✗ Voice recognition module error: {e}")
        return False
    
    try:
        from task_automation import TaskAutomation
        print("✓ Task automation module loaded")
    except Exception as e:
        print(f"✗ Task automation module error: {e}")
        return False
    
    try:
        from config import VOICE_SETTINGS, APPLICATIONS
        print("✓ Config module loaded")
    except Exception as e:
        print(f"✗ Config module error: {e}")
        return False
    
    return True


def test_voice_input():
    """Test actual voice input"""
    print_test_header("Testing Voice Input")
    
    try:
        from voice_recognition_module import VoiceAssistant
        
        voice = VoiceAssistant()
        
        print("Please say something (timeout in 5 seconds)...")
        command = voice.listen(timeout=5)
        
        if command:
            print(f"✓ Voice input successful: '{command}'")
            return True
        else:
            print("✗ No voice detected")
            return False
    except Exception as e:
        print(f"✗ Voice input error: {e}")
        return False


def test_task_automation():
    """Test task automation features"""
    print_test_header("Testing Task Automation")
    
    try:
        from task_automation import TaskAutomation
        
        tasks = TaskAutomation()
        
        # Test time
        time_result = tasks.get_time()
        print(f"✓ Time function: {time_result}")
        
        # Test date
        date_result = tasks.get_date()
        print(f"✓ Date function: {date_result}")
        
        # Test system info
        system_result = tasks.get_system_info()
        print(f"✓ System info: {system_result}")
        
        return True
    except Exception as e:
        print(f"✗ Task automation error: {e}")
        return False


def test_weather():
    """Test weather function"""
    print_test_header("Testing Weather API")
    
    try:
        from task_automation import TaskAutomation
        
        tasks = TaskAutomation()
        weather = tasks.get_weather()
        
        if "error" not in weather.lower() and weather:
            print(f"✓ Weather: {weather}")
            return True
        else:
            print(f"✗ Weather API issue: {weather}")
            return False
    except Exception as e:
        print(f"✗ Weather error: {e}")
        print("  Note: Internet connection required")
        return False


def run_all_tests(interactive=False):
    """Run all tests"""
    print("\n" + "="*50)
    print("VOICE ASSISTANT - COMPONENT TEST")
    print("="*50)
    
    results = {}
    
    # Test imports
    success, failed = test_imports()
    results['Imports'] = success
    if not success:
        print(f"\n⚠️  Failed packages: {', '.join(failed)}")
        print("Run: pip install -r requirements.txt")
        return results
    
    # Test modules
    if not test_modules():
        results['Local Modules'] = False
        return results
    results['Local Modules'] = True
    
    # Test microphone
    if test_microphone():
        results['Microphone'] = True
    else:
        results['Microphone'] = False
        print("⚠️  Microphone issues detected")
    
    # Test TTS
    if test_tts():
        results['Text-to-Speech'] = True
    else:
        results['Text-to-Speech'] = False
        print("⚠️  TTS issues detected")
    
    # Test task automation
    results['Task Automation'] = test_task_automation()
    
    # Test weather
    results['Weather API'] = test_weather()
    
    # Interactive tests
    if interactive:
        try:
            response = input("\n\nRun voice input test? (y/n): ").lower()
            if response == 'y':
                results['Voice Input'] = test_voice_input()
        except:
            pass
    
    # Summary
    print("\n" + "="*50)
    print("TEST SUMMARY")
    print("="*50)
    
    for test_name, passed in results.items():
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name}: {status}")
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ All tests passed! Ready to use.")
        return True
    else:
        print("\n⚠️  Some tests failed. Check errors above.")
        return False


def main():
    """Entry point"""
    try:
        interactive = '-i' in sys.argv or '--interactive' in sys.argv
        success = run_all_tests(interactive=interactive)
        
        input("\n\nPress Enter to exit...")
        
    except KeyboardInterrupt:
        print("\n\nTest cancelled")
    except Exception as e:
        print(f"\n\nFatal error: {e}")


if __name__ == "__main__":
    main()
