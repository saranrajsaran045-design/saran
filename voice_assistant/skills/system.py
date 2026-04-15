"""System control skills"""
import os
import subprocess
import pyautogui
import json
from pathlib import Path

# Volume control using pycaw
try:
    from ctypes import cast, POINTER
    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    has_pycaw = True
except:
    has_pycaw = False

CONFIG_PATH = Path(__file__).parent.parent / "config.json"

def get_volume():
    """Get current volume level (0-100)"""
    if has_pycaw:
        try:
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            return int(volume.GetMasterVolumeLevelScalar() * 100)
        except:
            return 50
    return 50

def set_volume(level):
    """Set volume level (0-100)"""
    if has_pycaw:
        try:
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            volume.SetMasterVolumeLevelScalar(level / 100, None)
            return f"Volume set to {level}%"
        except Exception as e:
            return f"Error setting volume: {e}"
    return "Volume control not available"

def volume_up():
    """Increase volume by 10%"""
    current = get_volume()
    new_vol = min(100, current + 10)
    return set_volume(new_vol)

def volume_down():
    """Decrease volume by 10%"""
    current = get_volume()
    new_vol = max(0, current - 10)
    return set_volume(new_vol)

def mute():
    """Mute audio"""
    if has_pycaw:
        try:
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            volume.SetMute(1, None)
            return "Audio muted"
        except:
            pass
    return "Mute not available"

def unmute():
    """Unmute audio"""
    if has_pycaw:
        try:
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            volume.SetMute(0, None)
            return "Audio unmuted"
        except:
            pass
    return "Unmute not available"

def open_app(app=None, app_name=None):
    """Open an application"""
    if app is None and app_name is None:
        return "Please specify an app name"
    app_name = app or app_name
    app_map = {
        'notepad': 'notepad.exe',
        'calculator': 'calc.exe',
        'paint': 'mspaint.exe',
        'explorer': 'explorer.exe',
        'browser': 'msedge.exe',
        'chrome': 'chrome.exe',
        'firefox': 'firefox.exe',
        'word': 'winword.exe',
        'excel': 'excel.exe',
        'powershell': 'powershell.exe',
        'cmd': 'cmd.exe',
        'settings': 'ms-settings:',
        'control': 'control.exe',
        'task manager': 'taskmgr.exe',
        'file manager': 'explorer.exe',
    }

    exe = app_map.get(app_name.lower())

    # Try to open directly if it's a known app
    if exe:
        try:
            if exe.startswith('ms-'):
                os.system(f"start {exe}")
            else:
                subprocess.Popen(exe, shell=True)
            return f"Opening {app_name}"
        except Exception as e:
            return f"Error opening {app_name}: {e}"

    # Try to open as generic command
    try:
        os.system(f"start {app_name}")
        return f"Opening {app_name}"
    except:
        pass

    return f"Could not open {app_name}. Try notepad, calculator, browser, etc."

def close_app(app_name):
    """Close an application"""
    try:
        # Kill process by name
        subprocess.run(f"taskkill /f /im {app_name}.exe", shell=True)
        return f"Closed {app_name}"
    except:
        return f"Could not close {app_name}"

def shutdown():
    """Shutdown the computer"""
    try:
        os.system("shutdown /s /t 0")
        return "Shutting down..."
    except:
        return "Could not shutdown"

def restart():
    """Restart the computer"""
    try:
        os.system("shutdown /r /t 0")
        return "Restarting..."
    except:
        return "Could not restart"

def lock():
    """Lock the computer"""
    try:
        os.system("rundll32.exe user32.dll,LockWorkStation")
        return "Computer locked"
    except:
        return "Could not lock"

def screenshot():
    """Take a screenshot"""
    try:
        import datetime
        filename = f"screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        pyautogui.screenshot(filename)
        return f"Screenshot saved as {filename}"
    except Exception as e:
        return f"Error taking screenshot: {e}"

def status():
    """Get system status"""
    import platform
    info = {
        'OS': platform.system() + ' ' + platform.release(),
        'Computer': platform.node(),
        'Processor': platform.processor(),
        'Volume': f"{get_volume()}%",
    }
    return "\n".join([f"{k}: {v}" for k, v in info.items()])