"""
System control commands — volume, brightness, Bluetooth, screenshot.
"""

import re
import random

from config import COMMAND_CONFIRMATIONS
from core.speech import Speak
from services import volume, system_control


# ---- Volume ----

def handle_volume(data):
    """Handles 'set volume to X' commands."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    nums = re.findall(r'\d+', data)
    if nums:
        vol_percent = int(nums[0])
        if volume.set_volume_percent(vol_percent):
            Speak(f"Volume set to {vol_percent} percent.")
        else:
            Speak("Sorry boss, I could not adjust the volume.")
    else:
        Speak("I didn't catch the volume level you wanted.")


def handle_mute():
    """Mutes the system audio."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    volume.mute()
    Speak("System muted.")


def handle_full_volume():
    """Sets system audio to maximum."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    volume.full_volume()
    Speak("Volume set to maximum.")


# ---- Brightness ----

def _extract_number(text):
    """Extracts a number from text, trying word-to-number conversion first."""
    from word2number import w2n
    for word in text.split():
        try:
            return w2n.word_to_num(word)
        except Exception:
            continue
    digits = re.findall(r'\d+', text)
    if digits:
        return int(digits[0])
    return None


def handle_brightness(data):
    """Handles 'set brightness to X' commands."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    brightness_level = _extract_number(data)
    if brightness_level is not None:
        if system_control.set_brightness_percent(brightness_level):
            Speak(f"Brightness set to {brightness_level} percent.")
        else:
            Speak("Sorry boss, I could not adjust the brightness.")
    else:
        Speak("Please tell me the brightness level as a number (0-100).")


# ---- Screenshot ----

def _extract_numbers_from_text(text):
    """Extracts multiple numbers from text (supports word numbers)."""
    from word2number import w2n
    parts = text.split()
    nums = []
    for part in parts:
        try:
            nums.append(w2n.word_to_num(part))
            continue
        except Exception:
            pass
        digits = re.sub(r'\D', '', part)
        if digits:
            if len(digits) > 3:
                for i in range(0, len(digits), 3):
                    nums.append(int(digits[i:i + 3]))
            else:
                nums.append(int(digits))
    return nums


def handle_screenshot(data):
    """Handles 'take screenshot' or 'screen snip' commands."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    if "region" in data:
        nums = _extract_numbers_from_text(data)
        if len(nums) >= 4:
            region = tuple(nums[:4])
            if system_control.take_screensnip("snip_region.png", region=region):
                Speak("Region screenshot taken and saved.")
            else:
                Speak("Sorry boss, I couldn't take the region screenshot.")
        else:
            Speak("Please specify the region as four numbers: left, top, right, bottom.")
    else:
        if system_control.take_screensnip("snip_full.png"):
            Speak("Full screen screenshot taken and saved.")
        else:
            Speak("Sorry boss, I couldn't take the screenshot.")


# ---- Bluetooth ----

def handle_bluetooth_on():
    """Enables Bluetooth adapters."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    if system_control.toggle_bluetooth(True):
        Speak("Bluetooth turned on.")
    else:
        Speak("Sorry boss, I couldn't enable Bluetooth. Please run me as administrator.")


def handle_bluetooth_off():
    """Disables Bluetooth adapters."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    if system_control.toggle_bluetooth(False):
        Speak("Bluetooth turned off.")
    else:
        Speak("Sorry boss, I couldn't disable Bluetooth. Please run me as administrator.")
