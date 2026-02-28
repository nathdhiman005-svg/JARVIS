"""
Cache management utilities — save, load, and local file opening.
"""

import os
import json
import subprocess

from core.speech import Speak


def save_cache(data, cache_file):
    """Saves data to a JSON cache file, creating directories as needed."""
    os.makedirs(os.path.dirname(cache_file), exist_ok=True)
    with open(cache_file, 'w') as f:
        json.dump(data, f, indent=4)


def load_cache(cache_file):
    """Loads data from a JSON cache file. Returns None if the file doesn't exist."""
    if os.path.exists(cache_file):
        with open(cache_file, 'r') as f:
            return json.load(f)
    return None


def open_local_path(path):
    """Opens a file by switching to its directory and launching it."""
    try:
        directory = os.path.dirname(path)
        filename = os.path.basename(path)
        os.chdir(directory)
        subprocess.Popen(filename, shell=True)
    except Exception as e:
        print(f"Error opening path: {e}")
        Speak("Sorry boss, I encountered an error trying to open that.")
