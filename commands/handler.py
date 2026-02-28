"""
Main command dispatcher — routes recognized speech to the appropriate handler.
"""

import time
import speech_recognition as sr

from core.speech import Speak
from commands import app_launcher, system_commands, weather, utilities, music


def recognize_main():
    """Listens for a single voice command and dispatches it to the correct handler."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for a command...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        data = r.recognize_google(audio)
        data = data.lower()
        print("You said: " + data)

        if not data:
            print("Could not understand the audio.")
            return

        # --- Rescan Commands ---
        if "update my apps" in data or "rescan shortcuts" in data:
            app_launcher.handle_rescan_shortcuts()

        elif "update my files" in data or "rescan files" in data:
            app_launcher.handle_rescan_files()

        elif "update my folders" in data or "rescan folders" in data:
            app_launcher.handle_rescan_folders()

        # --- Open / Launch / Play ---
        elif "open" in data or "launch" in data or "play" in data:
            app_launcher.handle_open_command(data)
            time.sleep(1)

        # --- General Queries ---
        elif "how are you" in data or "how r u" in data:
            utilities.handle_how_are_you()

        elif ("what is the time" in data or "what time is it" in data
              or "tell the time" in data or "what time it is" in data):
            utilities.handle_time()

        elif "what day is it" in data or "what day is today" in data or "tell the day" in data:
            utilities.handle_day()

        elif ("what is the date" in data or "what's the date" in data
              or "tell me the date" in data):
            utilities.handle_date()

        # --- Weather ---
        elif "weather" in data:
            weather.handle_weather(data)
            time.sleep(1)

        # --- Location ---
        elif "where am i" in data or "my current location" in data or "what is my location" in data:
            weather.tell_current_location()
            time.sleep(1)

        # --- Distance ---
        elif "distance between" in data:
            weather.calculate_distance(data)
            time.sleep(1)

        # --- Volume ---
        elif ('set volume to' in data or 'volume to' in data
              or 'volume set to' in data or 'increase volume to' in data
              or 'decrease volume to' in data):
            system_commands.handle_volume(data)
            time.sleep(1)

        elif 'mute' in data:
            system_commands.handle_mute()
            time.sleep(1)

        elif 'full volume' in data or 'max volume' in data:
            system_commands.handle_full_volume()
            time.sleep(1)

        # --- Brightness ---
        elif "brightness" in data:
            system_commands.handle_brightness(data)
            time.sleep(1)

        # --- Screenshot ---
        elif "take screenshot" in data or "screen snip" in data:
            system_commands.handle_screenshot(data)
            time.sleep(1)

        # --- Song Recognition ---
        elif "guess the song" in data or "recognize the song" in data or "what song is this" in data:
            music.handle_song_recognition()
            time.sleep(1)

        # --- Bluetooth ---
        elif "turn on bluetooth" in data or "enable bluetooth" in data:
            system_commands.handle_bluetooth_on()
            time.sleep(1)

        elif "turn off bluetooth" in data or "disable bluetooth" in data:
            system_commands.handle_bluetooth_off()
            time.sleep(1)

        # --- Fallback ---
        else:
            Speak("I'm sorry boss, I don't understand that command.")

    except sr.UnknownValueError:
        print("Jarvis did not understand your request")
    except sr.RequestError as e:
        print(f"Could not request results from Google; {e}")
        Speak("Sorry boss, I'm having trouble connecting to the speech service.")
