"""
Music / song recognition commands using Shazam.
"""

import speech_recognition as sr
from shazamio import Shazam
import asyncio

from core.speech import Speak


def handle_song_recognition():
    """Records audio from the microphone and attempts to identify the song via Shazam."""

    async def recognize_song_from_file(file_path):
        shazam = Shazam()
        out = await shazam.recognize(file_path)
        try:
            track = out['track']
            song = track['title']
            artist = track['subtitle']
            Speak(f"This sounds like {song} by {artist}.")
        except Exception:
            Speak("Sorry, I couldn't recognize the song.")

    def recognize_song_live(duration=10, file_path="temp_song.wav"):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            Speak(f"Listening to the song for {duration} seconds...")
            r.adjust_for_ambient_noise(source, duration=0.3)
            audio = r.record(source, duration=duration)

        with open(file_path, "wb") as f:
            f.write(audio.get_wav_data())

        asyncio.run(recognize_song_from_file(file_path))

    recognize_song_live()
