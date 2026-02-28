# JARVIS — Personal Voice Assistant

A modular, offline-capable voice assistant for Windows built with Python. JARVIS listens for a wake word using [Vosk](https://alphacephei.com/vosk/) (offline speech recognition), then processes commands via Google Speech Recognition.

## Features

- **Wake Word Detection** — Offline keyword spotting via Vosk ("Hey Jarvis")
- **App Launcher** — Fuzzy-searches Desktop & Start Menu shortcuts, files, and folders across all drives
- **Volume Control** — Set, mute, or maximize system volume
- **Brightness Control** — Adjust screen brightness by percentage
- **Weather Forecast** — Detailed weather + air quality reports via WeatherAPI
- **Location Detection** — IP-based geolocation
- **Distance Calculator** — Great-circle distance between two cities
- **Song Recognition** — Identify playing music via Shazam
- **Screenshot** — Full screen or region capture
- **Bluetooth Toggle** — Enable/disable Bluetooth adapters
- **Windows Settings** — Voice-open any Windows Settings page
- **Time, Date & Day** — Quick time/date queries

## Project Structure

```
JARVIS/
├── main.py                  # Entry point
├── config.py                # All constants, paths, and response templates
├── state.py                 # Shared mutable runtime state
├── requirements.txt         # Python dependencies
│
├── core/                    # Core engine
│   ├── speech.py            # Text-to-speech (Speak) and speech recognition
│   └── wake_word.py         # Vosk wake word detection loop
│
├── commands/                # Voice command handlers
│   ├── handler.py           # Main dispatcher — routes speech to handlers
│   ├── app_launcher.py      # Open/launch/play apps, files, folders
│   ├── system_commands.py   # Volume, brightness, bluetooth, screenshot
│   ├── weather.py           # Weather, location, distance
│   ├── utilities.py         # Time, date, day, greetings
│   └── music.py             # Shazam song recognition
│
├── services/                # Backend services
│   ├── cache.py             # JSON cache save/load, open_local_path()
│   ├── scanner.py           # Shortcut, file, and folder indexing
│   ├── system_control.py    # Brightness, bluetooth, location service, screenshot
│   └── volume.py            # Volume control via pycaw
│
├── assets/                  # Audio assets (user-provided)
│   └── feedback.wav         # Volume change feedback sound (optional)
│
├── data/                    # Runtime caches (auto-generated, git-ignored)
│
└── vosk-model-small-en-us-0.15/  # Vosk speech model (download separately)
```

## Prerequisites

- **Python 3.10+**
- **Windows 10/11**
- **FFmpeg** — Required by pydub for audio playback
- **Vosk Model** — Offline speech model for wake word detection
- **Microphone** — For voice input

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/JARVIS.git
cd JARVIS
```

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Install FFmpeg

```powershell
winget install --id Gyan.FFmpeg -e
```

> Restart your terminal after installing so the PATH update takes effect.

### 5. Download the Vosk model

Download [vosk-model-small-en-us-0.15](https://alphacephei.com/vosk/models) and extract it into the project root so the folder `vosk-model-small-en-us-0.15/` exists at the same level as `main.py`.

### 6. Configure API keys

Copy the example env file and fill in your keys:

```powershell
Copy-Item apis.env.example apis.env
```

Edit `apis.env` with your actual API keys:

```dotenv
GEMINI_API_KEY=your_gemini_api_key_here
SEARCH_API_KEY=your_search_api_key_here
WEATHERAPI_KEY=your_weatherapi_key_here
```

You can get a free weather API key from [weatherapi.com](https://www.weatherapi.com/).

### 7. (Optional) Add feedback sound

Place a `feedback.wav` file in the `assets/` folder if you want an audible confirmation when the volume is changed.

## Usage

```powershell
python main.py
```

JARVIS will:
1. Load cached indexes of your apps, files, and folders (or perform a first-time scan)
2. Start listening for the wake word **"Hey Jarvis"**
3. After hearing the wake word, listen for your command

### Example Commands

| Command | Action |
|---|---|
| "Open Chrome" | Launches Google Chrome |
| "Play my music folder" | Opens your music folder |
| "Set volume to 50" | Sets system volume to 50% |
| "Set brightness to 70" | Sets screen brightness to 70% |
| "What's the weather in London" | Gives a full weather report |
| "Where am I" | Tells your current location |
| "Distance between Delhi and Mumbai" | Calculates the distance |
| "What time is it" | Tells the current time |
| "Take screenshot" | Captures the full screen |
| "Turn on Bluetooth" | Enables Bluetooth |
| "What song is this" | Identifies a playing song |
| "Update my apps" | Re-scans shortcuts |

## License

This project is for personal/educational use.
