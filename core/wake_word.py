"""
Vosk-based wake word detection for JARVIS.

Continuously listens via the microphone using Vosk for offline keyword
spotting. When a wake word is detected, calls the provided callback.
"""

import json
import queue
import random

import vosk
import sounddevice as sd

from config import MODEL_PATH, WAKE_WORDS, INITIAL_GREETINGS, SECONDARY_GREETINGS
from core.speech import Speak

# --- Vosk Model Setup ---
vosk_model = vosk.Model(MODEL_PATH)
vosk_recognizer = vosk.KaldiRecognizer(vosk_model, 16000, json.dumps(WAKE_WORDS))

# --- Audio Queue ---
audio_queue = queue.Queue()

# Track whether the first greeting has been spoken
first_greeting_done = False


def audio_callback(indata, frames, time, status):
    """Called by the sounddevice stream for each audio block."""
    if status:
        print(status)
    audio_queue.put(bytes(indata))


def listen_for_wake_word(on_wake):
    """
    Main listening loop using Vosk.

    Args:
        on_wake: A callable invoked each time the wake word is detected.
    """
    global first_greeting_done

    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=audio_callback):
        print("Waiting for a keyword... (e.g., 'Hey Jarvis')")
        while True:
            data = audio_queue.get()
            if vosk_recognizer.AcceptWaveform(data):
                result_json = vosk_recognizer.Result()
                result = json.loads(result_json)
                text = result.get('text', '')

                # Check if any wake word is in the recognized text
                if any(word in text for word in WAKE_WORDS):
                    print(f"Wake word detected: '{text}'")

                    if not first_greeting_done:
                        Speak(random.choice(INITIAL_GREETINGS))
                        first_greeting_done = True
                    else:
                        Speak(random.choice(SECONDARY_GREETINGS))

                    on_wake()
                    print("\nWaiting for a keyword... (e.g., 'Hey Jarvis')")
                    # Clear the audio queue to avoid stale data
                    with audio_queue.mutex:
                        audio_queue.queue.clear()
