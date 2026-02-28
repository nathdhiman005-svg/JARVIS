"""
JARVIS — Personal Voice Assistant
==================================
Entry point for the application.

Run this file to start JARVIS:
    python main.py
"""

import state
from config import SHORTCUT_CACHE, USER_FILES_CACHE, FOLDER_CACHE
from services.cache import load_cache, save_cache
from services.scanner import scan_all_shortcuts, scan_user_files, scan_folders
from core.wake_word import listen_for_wake_word
from commands.handler import recognize_main


def initialize():
    """Load caches from disk or perform initial scans if no cache exists."""

    # Shortcuts (Desktop & Start Menu apps)
    state.ALL_SHORTCUTS = load_cache(SHORTCUT_CACHE) or {}
    if not state.ALL_SHORTCUTS:
        state.ALL_SHORTCUTS = scan_all_shortcuts()
        save_cache(state.ALL_SHORTCUTS, SHORTCUT_CACHE)

    # User files (media, docs, images across all drives)
    state.ALL_USER_FILES = load_cache(USER_FILES_CACHE) or {}
    if not state.ALL_USER_FILES:
        state.ALL_USER_FILES = scan_user_files()
        save_cache(state.ALL_USER_FILES, USER_FILES_CACHE)

    # Folders across all drives
    state.ALL_FOLDERS = load_cache(FOLDER_CACHE) or {}
    if not state.ALL_FOLDERS:
        state.ALL_FOLDERS = scan_folders()
        save_cache(state.ALL_FOLDERS, FOLDER_CACHE)

    print(
        f"--- Ready. Loaded {len(state.ALL_SHORTCUTS)} shortcuts, "
        f"{len(state.ALL_USER_FILES)} user files, and "
        f"{len(state.ALL_FOLDERS)} folders from cache. ---"
    )


if __name__ == "__main__":
    initialize()
    listen_for_wake_word(on_wake=recognize_main)
