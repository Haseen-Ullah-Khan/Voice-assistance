"""
Voice Recognition Module
Handles speech-to-text and text-to-speech functionality
"""

import speech_recognition as sr
import pyttsx3
import threading


class VoiceAssistant:
    def __init__(self):
        """Initialize the voice assistant with recognizer and speaker"""
        self.recognizer = sr.Recognizer()
        self.speaker = pyttsx3.init()
        
        # Configure speaker properties
        self.speaker.setProperty('rate', 150)  # Speed of speech
        self.speaker.setProperty('volume', 0.9)  # Volume (0-1)
        
    def speak(self, text):
        """
        Convert text to speech
        Args:
            text: String to be spoken
        """
        print(f"[Assistant]: {text}")
        self.speaker.say(text)
        self.speaker.runAndWait()
    
    def speak_async(self, text):
        """
        Speak asynchronously without blocking
        Args:
            text: String to be spoken
        """
        thread = threading.Thread(target=self.speak, args=(text,))
        thread.daemon = True
        thread.start()
    
    def listen(self, timeout=10, phrase_time_limit=5):
        """
        Listen for voice input and convert to text
        Args:
            timeout: How long to wait for speech before timeout
            phrase_time_limit: Max length of phrase to record
        Returns:
            Recognized text or empty string if failed
        """
        try:
            with sr.Microphone() as source:
                print("[Listening...] Speak now...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                
            print("[Processing...] Analyzing speech...")
            text = self.recognizer.recognize_google(audio)
            print(f"[You]: {text}")
            return text.lower()
            
        except sr.UnknownValueError:
            error_msg = "Sorry, I couldn't understand that. Please speak again."
            print(f"[Error]: Could not understand audio")
            self.speak(error_msg)
            return ""
        except sr.RequestError as e:
            error_msg = "There was an issue with the speech recognition service."
            print(f"[Error]: {str(e)}")
            self.speak(error_msg)
            return ""
        except Exception as e:
            error_msg = "An error occurred while listening."
            print(f"[Error]: {str(e)}")
            self.speak(error_msg)
            return ""
    
    def set_voice_rate(self, rate):
        """
        Set the speech rate
        Args:
            rate: Rate of speech (typically 50-300)
        """
        self.speaker.setProperty('rate', rate)
    
    def set_voice_volume(self, volume):
        """
        Set the speaker volume
        Args:
            volume: Volume level (0.0 to 1.0)
        """
        self.speaker.setProperty('volume', max(0.0, min(1.0, volume)))
