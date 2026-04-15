"""Entry point for voice assistant"""
import threading
from assistant import VoiceAssistant
from ui.app import start_web_ui

def main():
    print("=" * 50)
    print("  VOICE ASSISTANT - Starting...")
    print("=" * 50)

    # Create assistant
    assistant = VoiceAssistant()

    # Start web UI in background thread
    web_thread = threading.Thread(target=start_web_ui)
    web_thread.daemon = True
    web_thread.start()

    print("Web UI started at http://localhost:5000")
    print("Say 'hey assistant' to activate")
    print("Press Ctrl+C to stop")
    print("=" * 50)

    # Start assistant (blocking)
    try:
        assistant.start()
    except KeyboardInterrupt:
        print("\nStopping assistant...")
        assistant.stop()
        print("Goodbye!")

if __name__ == "__main__":
    main()