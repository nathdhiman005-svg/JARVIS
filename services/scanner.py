"""
File, folder, and shortcut scanning utilities.

These functions index the system to build searchable caches of
applications, user files, and folders.
"""

import os
import string
import win32com.client

from config import FILE_EXTENSIONS, EXCLUDED_DIRS
from core.speech import Speak


def scan_all_shortcuts():
    """Scans the Desktop and Start Menu for .lnk shortcut files."""
    print("--- Scanning all shortcuts (Desktop & Start Menu)... ---")
    Speak("Indexing your applications from the Desktop and Start Menu.")

    all_shortcuts = {}
    shell = win32com.client.Dispatch("WScript.Shell")

    shortcut_paths = [
        shell.SpecialFolders("Desktop"),
        shell.SpecialFolders("AllUsersDesktop"),
        shell.SpecialFolders("StartMenu"),
        shell.SpecialFolders("AllUsersStartMenu"),
    ]

    for path in shortcut_paths:
        try:
            for root, dirs, files in os.walk(path):
                for item in files:
                    if item.lower().endswith('.lnk'):
                        try:
                            shortcut_path = os.path.join(root, item)
                            shortcut = shell.CreateShortcut(shortcut_path)
                            target = shortcut.TargetPath
                            app_name = os.path.splitext(item)[0].lower()
                            if target and os.path.exists(target):
                                all_shortcuts[app_name] = target
                        except Exception:
                            continue
        except Exception:
            continue

    print(f"--- Scan complete. Found {len(all_shortcuts)} shortcuts. ---")
    return all_shortcuts


def scan_user_files():
    """Performs a full scan of all drives for common user files (media, docs, images)."""
    print("--- Starting full disk scan to index user files. This may take a while... ---")
    Speak("Performing a one-time scan for your personal documents and media. This may take a few minutes.")

    discovered_files = {}
    available_drives = ['%s:\\' % d for d in string.ascii_uppercase if os.path.exists('%s:' % d)]

    for drive in available_drives:
        for root, dirs, files in os.walk(drive):
            dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]

            for file in files:
                if any(file.lower().endswith(ext) for ext in FILE_EXTENSIONS):
                    try:
                        filepath = os.path.join(root, file)
                        file_name = os.path.splitext(file)[0].lower()
                        if file_name in discovered_files:
                            parent_folder = os.path.basename(os.path.dirname(filepath)).lower()
                            file_name = f"{file_name} in {parent_folder}"
                        discovered_files[file_name] = filepath
                    except Exception:
                        continue

    print(f"--- User file scan complete. Found {len(discovered_files)} files. ---")
    Speak("Your personal file index has been built successfully.")
    return discovered_files


def scan_folders():
    """Performs a full scan of all drives for folders."""
    print("--- Starting full disk scan to index folders. This may take a while... ---")
    Speak("Performing a one-time scan to index your folders. This might take a few minutes.")

    discovered_folders = {}
    available_drives = ['%s:\\' % d for d in string.ascii_uppercase if os.path.exists('%s:' % d)]

    for drive in available_drives:
        for root, dirs, files in os.walk(drive):
            dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]

            for dir_name in dirs:
                folder_name = dir_name.lower()
                folder_path = os.path.join(root, dir_name)

                if len(folder_name) > 3 and "system" not in folder_name:
                    if folder_name in discovered_folders:
                        parent_folder = os.path.basename(root).lower()
                        if parent_folder:
                            folder_name = f"{folder_name} in {parent_folder}"
                    discovered_folders[folder_name] = folder_path

    print(f"--- Folder scan complete. Found {len(discovered_folders)} folders. ---")
    Speak("Your folder index has been built successfully.")
    return discovered_folders
