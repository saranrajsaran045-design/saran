"""Main voice assistant class"""
import speech_recognition as sr
import json
from pathlib import Path
from brain.commands import CommandParser, execute_command
from audio.tts import speak_async

CONFIG_PATH = Path(__file__).parent / "config.json"

class VoiceAssistant:
    def __init__(self):
        self.running = False
        self.listenening = False
        self.last_command = ""
        self.last_response = ""
        self.status = "idle"  # idle, listening, processing, speaking

        self.parser = CommandParser()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        # Load config
        try:
            with open(CONFIG_PATH) as f:
                self.config = json.load(f)
        except:
            self.config = {'wake_word': 'hey assistant', 'voice_enabled': True}

        # Adjust for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)

    def start(self):
        """Start the assistant"""
        self.running = True
        self.listen_for_wake_word()

    def stop(self):
        """Stop the assistant"""
        self.running = False

    def listen_for_wake_word(self):
        """Continuously listen for wake word"""
        print("Listening for wake word...")

        while self.running:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=3)

                text = self.recognizer.recognize_google(audio).lower()

                if self.config['wake_word'].lower() in text:
                    print("Wake word detected!")
                    self.status = "listening"
                    self.on_wake_word_detected()
                    self.listen_for_command()

            except sr.exceptions.WaitTimeoutError:
                pass
            except sr.exceptions.UnknownValueError:
                pass
            except Exception as e:
                print(f"Wake word error: {e}")

    def on_wake_word_detected(self):
        """Called when wake word is detected"""
        if self.config.get('voice_enabled', True):
            speak_async("Yes?")

    def listen_for_command(self):
        """Listen for a voice command"""
        print("Listening for command...")

        try:
            with self.microphone as source:
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=10)

            text = self.recognizer.recognize_google(audio).lower()
            print(f"Command: {text}")
            self.last_command = text
            self.status = "processing"

            # Parse and execute command
            skill, action, params = self.parser.parse(text)
            response = execute_command(skill, action, params)

            self.last_response = response
            self.status = "speaking"

            print(f"Response: {response}")

            if self.config.get('voice_enabled', True):
                speak_async(response)

            self.status = "idle"

        except sr.exceptions.WaitTimeoutError:
            self.last_response = "No command detected"
            self.status = "idle"
        except sr.exceptions.UnknownValueError:
            self.last_response = "Sorry, I didn't understand that"
            self.status = "idle"
        except Exception as e:
            self.last_response = f"Error: {e}"
            self.status = "idle"

    def process_command(self, text):
        """Process a text command (from web UI)"""
        self.last_command = text
        self.status = "processing"

        skill, action, params = self.parser.parse(text)
        response = execute_command(skill, action, params)

        self.last_response = response
        self.status = "idle"
        return response

    def get_status(self):
        """Get current status"""
        return {
            'status': self.status,
            'last_command': self.last_command,
            'last_response': self.last_response,
            'wake_word': self.config.get('wake_word', 'hey assistant')
        }