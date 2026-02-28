"""
Configuration constants, paths, and response templates for JARVIS.
"""

import os
import shutil

# --- Base Paths ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
MODEL_PATH = os.path.join(BASE_DIR, "vosk-model-small-en-us-0.15")
ENV_PATH = os.path.join(BASE_DIR, "apis.env")

# --- FFmpeg Path ---
# Auto-detect ffmpeg from PATH or common winget install location
def _find_ffmpeg():
    found = shutil.which("ffmpeg")
    if found:
        return found
    # Fallback: check the default winget install directory
    winget_dir = os.path.expandvars(
        r"%LOCALAPPDATA%\Microsoft\WinGet\Packages"
    )
    if os.path.isdir(winget_dir):
        for folder in os.listdir(winget_dir):
            if "FFmpeg" in folder:
                candidate = os.path.join(winget_dir, folder)
                for root, dirs, files in os.walk(candidate):
                    if "ffmpeg.exe" in files:
                        return os.path.join(root, "ffmpeg.exe")
    return None

FFMPEG_PATH = _find_ffmpeg()

# --- Cache File Paths ---
SHORTCUT_CACHE = os.path.join(DATA_DIR, "shortcut_cache.json")
USER_FILES_CACHE = os.path.join(DATA_DIR, "user_files_cache.json")
FOLDER_CACHE = os.path.join(DATA_DIR, "folder_cache.json")

# --- Wake Word Config ---
WAKE_WORDS = ["jarvis", "hey jarvis"]

# --- Priority Commands (non-file commands that can't be scanned) ---
PRIORITY_COMMANDS = {
    "recycle bin": "explorer.exe shell:RecycleBinFolder",
    "microsoft store": "start ms-windows-store:"
}

# --- Windows Settings URI Map ---
SETTINGS_MAP = {
    # General
    "settings": "ms-settings:",
    # System
    "display settings": "ms-settings:display",
    "sound settings": "ms-settings:sound",
    "notifications settings": "ms-settings:notifications",
    "power settings": "ms-settings:powersleep",
    "storage settings": "ms-settings:storagesense",
    # Bluetooth & Devices
    "bluetooth": "ms-settings:bluetooth",
    "printers": "ms-settings:printers",
    "mouse settings": "ms-settings:mousetouchpad",
    # Personalization
    "background settings": "ms-settings:personalization-background",
    "colors settings": "ms-settings:colors",
    "themes settings": "ms-settings:themes",
    "fonts settings": "ms-settings:fonts",
    "start settings": "ms-settings:start",
    "taskbar settings": "ms-settings:taskbar",
    # Network & Internet
    "network settings": "ms-settings:network-status",
    "ethernet settings": "ms-settings:network-ethernet",
    "vpn": "ms-settings:network-vpn",
    # Accounts
    "accounts settings": "ms-settings:accounts",
    "sign in options": "ms-settings:signinoptions",
    # Update & Security
    "update settings": "ms-settings:windowsupdate",
    "security": "ms-settings:windowsdefender",
    "backup": "ms-settings:backup",
    "find my device": "ms-settings:findmydevice",
}

# --- Response Templates ---
INITIAL_GREETINGS = [
    "At your service boss.",
    "Hello boss, I am online and ready.",
    "reporting for duty.",
    "How can I assist you?"
]

SECONDARY_GREETINGS = [
    "Yes, boss?",
    "Listening, boss.",
    "I'm here.",
    "How can I help?"
]

COMMAND_CONFIRMATIONS = [
    "Of course.",
    "As you wish boss.",
    "Right away boss.",
    "Consider it done."
]

# --- File Scanner Config ---
FILE_EXTENSIONS = [
    '.mp4', '.mkv', '.avi', '.mov',   # Video
    '.mp3', '.wav', '.flac',          # Audio
    '.pdf', '.docx', '.xlsx', '.pptx', '.txt',  # Documents
    '.jpg', '.jpeg', '.png', '.gif'   # Images
]

EXCLUDED_DIRS = [
    '$Recycle.Bin', 'System Volume Information', 'Windows',
    'ProgramData', 'AppData', 'PerfLogs'
]
