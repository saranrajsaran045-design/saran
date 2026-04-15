"""Text-to-speech module"""
import pyttsx3
import json
from pathlib import Path

CONFIG_PATH = Path(__file__).parent.parent / "config.json"

def get_engine():
    """Get or create TTS engine"""
    engine = pyttsx3.init()
    try:
        with open(CONFIG_PATH) as f:
            config = json.load(f)
        engine.setProperty('rate', config.get('voice_rate', 200))
        engine.setProperty('volume', config.get('voice_volume', 1.0))
    except:
        pass

    # Set voice if available
    voices = engine.getProperty('voices')
    if voices:
        engine.setProperty('voice', voices[0].id)

    return engine

def speak(text):
    """Speak text aloud"""
    try:
        engine = get_engine()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"TTS error: {e}")

def speak_async(text):
    """Speak text in background"""
    import threading
    thread = threading.Thread(target=speak, args=(text,))
    thread.daemon = True
    thread.start()

# Test
if __name__ == "__main__":
    print("Testing TTS...")
    speak("Hello! I am your voice assistant.")