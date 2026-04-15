"""Media control skills"""
import pyautogui
import time

def play():
    """Play media"""
    try:
        pyautogui.press('playpause')
        return "Playing media"
    except:
        return "Could not play media"

def pause():
    """Pause media"""
    try:
        pyautogui.press('playpause')
        return "Media paused"
    except:
        return "Could not pause media"

def next():
    """Next track"""
    try:
        pyautogui.press('nexttrack')
        return "Next track"
    except:
        return "Could not skip to next track"

def previous():
    """Previous track"""
    try:
        pyautogui.press('prevtrack')
        return "Previous track"
    except:
        return "Could not go to previous track"

def mute():
    """Mute media"""
    try:
        pyautogui.press('volumemute')
        return "Media muted"
    except:
        return "Could not mute"

def unmute():
    """Unmute media"""
    try:
        pyautogui.press('volumemute')
        return "Media unmuted"
    except:
        return "Could not unmute"

def volume_up():
    """Volume up"""
    try:
        pyautogui.press('volumeup')
        return "Volume increased"
    except:
        return "Could not increase volume"

def volume_down():
    """Volume down"""
    try:
        pyautogui.press('volumedown')
        return "Volume decreased"
    except:
        return "Could not decrease volume"

def stop():
    """Stop media"""
    try:
        pyautogui.press('stop')
        return "Media stopped"
    except:
        return "Could not stop media"

def status():
    """Media status"""
    return "Media controls available: play, pause, next, previous, mute, volume up/down"