"""
Application, file, and folder launching commands.

Handles "open", "launch", "play" voice commands as well as
rescan/update commands for the shortcut, file, and folder caches.
"""

import os
import random

from fuzzywuzzy import process

import state
from config import (
    COMMAND_CONFIRMATIONS,
    PRIORITY_COMMANDS,
    SETTINGS_MAP,
    SHORTCUT_CACHE,
    USER_FILES_CACHE,
    FOLDER_CACHE,
)
from core.speech import Speak
from services.cache import open_local_path, save_cache
from services.scanner import scan_all_shortcuts, scan_user_files, scan_folders


# ---- Rescan Handlers ----

def handle_rescan_shortcuts():
    """Re-scans desktop & start menu shortcuts and updates the cache."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    state.ALL_SHORTCUTS = scan_all_shortcuts()
    save_cache(state.ALL_SHORTCUTS, SHORTCUT_CACHE)


def handle_rescan_files():
    """Re-scans all drives for user files and updates the cache."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    state.ALL_USER_FILES = scan_user_files()
    save_cache(state.ALL_USER_FILES, USER_FILES_CACHE)


def handle_rescan_folders():
    """Re-scans all drives for folders and updates the cache."""
    Speak(random.choice(COMMAND_CONFIRMATIONS))
    state.ALL_FOLDERS = scan_folders()
    save_cache(state.ALL_FOLDERS, FOLDER_CACHE)


# ---- Open / Launch / Play ----

def handle_open_command(data):
    """
    Handles 'open', 'launch', 'play' commands.

    Determines whether the user wants a folder, file, setting, app,
    or generic match and performs a fuzzy search across all caches.
    """
    query = data.replace("open", "").replace("launch", "").replace("play", "").strip()

    # Intent 1: User explicitly asks for a FOLDER
    if "folder" in query:
        folder_query = query.replace("folder", "").strip()
        best_match, score = process.extractOne(folder_query, state.ALL_FOLDERS.keys())
        if score > 75:
            path_to_open = state.ALL_FOLDERS[best_match]
            Speak(random.choice(COMMAND_CONFIRMATIONS))
            Speak(f"Opening the folder {best_match}.")
            os.startfile(path_to_open)
        else:
            Speak(f"Sorry, I couldn't find a folder named '{folder_query}'.")

    # Intent 2: User explicitly asks for a FILE
    elif any(keyword in query for keyword in ["file", "document", "pdf", "video", "song"]):
        file_query = (query.replace("file", "").replace("document", "")
                      .replace("pdf", "").replace("video", "")
                      .replace("song", "").strip())
        best_match, score = process.extractOne(file_query, state.ALL_USER_FILES.keys())
        if score > 75:
            path_to_open = state.ALL_USER_FILES[best_match]
            Speak(random.choice(COMMAND_CONFIRMATIONS))
            Speak(f"Opening the file {best_match}.")
            open_local_path(path_to_open)
        else:
            Speak(f"Sorry, I couldn't find a file named '{file_query}'.")

    # Intent 3 (Default): Search everything with priority ordering
    else:
        # Check Windows Settings first
        if "settings" in query or "setting" in query:
            setting_query = query.replace("settings", "").replace("setting", "").strip()
            best_match, score = process.extractOne(setting_query, SETTINGS_MAP.keys())
            if score > 60:
                command = SETTINGS_MAP[best_match]
                Speak(random.choice(COMMAND_CONFIRMATIONS))
                Speak(f"Opening {best_match} settings.")
                os.system(f"start {command}")
            else:
                Speak("Sorry, I'm not sure which setting you mean.")
                os.system("start ms-settings:")
        else:
            # Search Priority: Priority Commands > Apps > Files > Folders
            priority_match, priority_score = process.extractOne(query, PRIORITY_COMMANDS.keys())
            app_match, app_score = process.extractOne(query, state.ALL_SHORTCUTS.keys())
            file_match, file_score = process.extractOne(query, state.ALL_USER_FILES.keys())
            folder_match, folder_score = process.extractOne(query, state.ALL_FOLDERS.keys())

            if priority_score > 85 and priority_score >= app_score:
                command = PRIORITY_COMMANDS[priority_match]
                Speak(random.choice(COMMAND_CONFIRMATIONS))
                Speak(f"Opening {priority_match}.")
                os.system(command)
            elif app_score > 80 and app_score >= file_score and app_score >= folder_score:
                path_to_open = state.ALL_SHORTCUTS[app_match]
                Speak(random.choice(COMMAND_CONFIRMATIONS))
                Speak(f"Opening the application {app_match}.")
                open_local_path(path_to_open)
            elif file_score > 75 and file_score >= folder_score:
                path_to_open = state.ALL_USER_FILES[file_match]
                Speak(random.choice(COMMAND_CONFIRMATIONS))
                Speak(f"Opening the file {file_match}.")
                open_local_path(path_to_open)
            elif folder_score > 75:
                path_to_open = state.ALL_FOLDERS[folder_match]
                Speak(random.choice(COMMAND_CONFIRMATIONS))
                Speak(f"Opening the folder {folder_match}.")
                os.startfile(path_to_open)
            else:
                Speak(f"Sorry boss, I couldn't find an app, file, or folder named '{query}'.")
