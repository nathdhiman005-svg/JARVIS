# services/volume.py
"""
System volume control using pycaw, with optional audio feedback via pydub.
"""

import os
import warnings
from pycaw.pycaw import AudioUtilities

# Suppress the ffmpeg warning before pydub imports
with warnings.catch_warnings():
    warnings.simplefilter("ignore", RuntimeWarning)
    from pydub import AudioSegment
    from pydub.playback import play

from config import ASSETS_DIR, FFMPEG_PATH

# Point pydub directly at ffmpeg so it never guesses
if FFMPEG_PATH:
    AudioSegment.converter = FFMPEG_PATH

FEEDBACK_WAV = os.path.join(ASSETS_DIR, "feedback.wav")


def set_volume_percent(percent):
    """
    Sets the master volume to a specific percentage (0-100)
    and plays a feedback sound.
    """
    try:
        speaker = AudioUtilities.GetSpeakers()
        volume = speaker.EndpointVolume

        percent = (max(0, min(100, percent))) / 100

        volume.SetMasterVolumeLevelScalar(percent, None)

        # Play feedback sound
        try:
            feedback_sound = AudioSegment.from_wav(FEEDBACK_WAV)
            play(feedback_sound)
        except FileNotFoundError:
            print(f"Warning: {FEEDBACK_WAV} not found. Skipping sound.")

        return True
    except Exception as e:
        print(f"Error setting volume: {e}")
        return False


def mute():
    """Mutes the system volume."""
    set_volume_percent(0)


def full_volume():
    """Sets the system volume to 100%."""
    set_volume_percent(100)
