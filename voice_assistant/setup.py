"""
Voice Assistant - Quick Setup & Run Script
"""
import subprocess
import sys
import os

def install_requirements():
    """Install all required packages"""
    print("=" * 50)
    print("  Installing dependencies...")
    print("=" * 50)

    packages = [
        'flask',
        'SpeechRecognition',  # Note: install speechrecognition first
        'pyttsx3',
        'pyautogui',
        'requests',
        'duckduckgo-search',
    ]

    for package in packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package], stdout=subprocess.DEVNULL)
            print(f"  ✓ {package} installed")
        except Exception as e:
            print(f"  ✗ Error installing {package}: {e}")

    # Try to install PyAudio (may fail on some systems)
    try:
        print("Installing PyAudio (for microphone)...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyaudio'], stdout=subprocess.DEVNULL)
        print("  ✓ PyAudio installed")
    except:
        print("  ⚠ PyAudio not installed (voice features disabled)")
        print("    To enable voice, install PyAudio manually:")
        print("    pip install pyaudio")

    print("\n" + "=" * 50)
    print("  Dependencies installed!")
    print("=" * 50)

def run_assistant():
    """Run the voice assistant"""
    print("\nStarting Voice Assistant...")
    print("Web UI will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop\n")

    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    subprocess.run([sys.executable, 'ui/app.py'])

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'install':
        install_requirements()
    else:
        run_assistant()