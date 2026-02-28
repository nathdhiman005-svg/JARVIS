"""
Text-to-Speech and Speech Recognition utilities for JARVIS.
"""

import pyttsx3
import speech_recognition as sr


def Speak(text):
    """Speaks the given text aloud using the pyttsx3 engine."""
    rate = 100
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', rate + 50)
    engine.say(text)
    engine.runAndWait()


def listen_command():
    """
    Listens for a single voice command via the microphone
    and returns the recognized text (lowercase).
    Raises sr.UnknownValueError or sr.RequestError on failure.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for a command...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    data = r.recognize_google(audio)
    data = data.lower()
    print("You said: " + data)
    return data
