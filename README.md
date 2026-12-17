# JARVIS -- AI Desktop Voice Assistant

JARVIS is a Python-based desktop voice assistant developed for Linux
Mint. It combines speech recognition, text-to-speech, online information
services, desktop utilities, reminders, and a Tkinter graphical user
interface.

The project is designed as a learning and demonstration project for
Python programming, desktop automation, voice interfaces, and modular
application development.

## Features

-   **Voice interaction:** Recognizes spoken English commands using
    SpeechRecognition and Google speech recognition.
-   **Text-to-speech:** Responds using `pyttsx3` with the eSpeak speech
    engine.
-   **Graphical interface:** Tkinter desktop window with conversation
    history and listening controls.
-   **Weather:** Retrieves current weather information using the wttr.in
    service.
-   **Wikipedia:** Retrieves short summaries for spoken topics.
-   **Technology news:** Reads recent headlines from the BBC Technology
    RSS feed.
-   **Reminders and alarms:** Schedules reminders and alarm
    notifications.
-   **Volume control:** Increases, decreases, mutes, unmutes, and sets
    system audio volume using `pactl`.
-   **File search:** Searches the user's home directory for matching
    filenames and can open a result.
-   **Application launcher:** Opens supported installed applications
    such as Firefox, Nemo, Terminal, Xed, Calculator, VS Code,
    LibreOffice, and VLC.
-   **Downloads shortcut:** Opens the user's Downloads folder.

## Technology Stack

  Area                      Technology
  ------------------------- -------------------------------
  Programming language      Python 3
  GUI                       Tkinter
  Speech recognition        SpeechRecognition
  Speech input backend      PyAudio / PortAudio
  Text-to-speech            pyttsx3
  Speech synthesis engine   eSpeak NG
  Weather service           wttr.in
  Knowledge summaries       Wikipedia Python package
  News source               BBC Technology RSS
  Notifications             notify-send / libnotify
  Linux audio control       PulseAudio-compatible `pactl`
  Operating system          Linux Mint

## Project Structure

``` text
virtual_assist/
├── main.py
├── gui.py
├── assistant.py
├── voice_engine.py
├── modules/
│   ├── __init__.py
│   ├── reminders.py
│   └── file_search.py
├── test_voice.py
├── test_mic.py
└── venv/
```

The `venv/` directory is a local Python virtual environment and should
not normally be uploaded to GitHub. Add it to `.gitignore`.

## Requirements

-   Linux Mint or a compatible Linux desktop.
-   Python 3.
-   Working microphone and speakers.
-   Internet connection for online speech recognition, weather,
    Wikipedia, and news.
-   The required Linux audio and speech packages.

## Installation

### 1. Install system dependencies

``` bash
sudo apt update
sudo apt install python3 python3-pip python3-venv python3-tk \
  portaudio19-dev espeak-ng libespeak1 pulseaudio-utils libnotify-bin
```

### 2. Clone the repository

Replace `YOUR-USERNAME` with your GitHub username.

``` bash
git clone https://github.com/YOUR-USERNAME/virtual_assist.git
cd virtual_assist
```

### 3. Create and activate a virtual environment

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Python dependencies

``` bash
pip install SpeechRecognition pyttsx3 pyaudio requests wikipedia plyer
```

If the project includes a `requirements.txt`, you can instead install
dependencies with:

``` bash
pip install -r requirements.txt
```

## Run the Application

From the project directory, activate the virtual environment and run:

``` bash
source venv/bin/activate
python gui.py
```

To run the command-line version, if required:

``` bash
python main.py
```

## Example Voice Commands

  Say this                             Expected action
  ------------------------------------ ----------------------------------
  `Hello Jarvis`                       JARVIS responds with a greeting
  `How are you?`                       JARVIS replies
  `Weather in Hyderabad`               Retrieves weather for Hyderabad
  `Tell me technology news`            Reads technology headlines
  `Who is Alan Turing`                 Searches for a Wikipedia summary
  `Remind me to study in 10 minutes`   Schedules a reminder
  `Set alarm for 5 minutes`            Schedules an alarm
  `Show reminders`                     Lists reminders
  `Cancel all reminders`               Cancels scheduled reminders
  `Increase volume`                    Raises system volume
  `Decrease volume`                    Lowers system volume
  `Mute` / `Unmute`                    Changes mute state
  `Set volume to 50`                   Sets volume to 50 percent
  `Open Firefox`                       Opens Firefox if installed
  `Open Downloads`                     Opens the Downloads folder
  `Search file resume`                 Searches for matching filenames
  `Stop listening`                     Stops voice listening

The exact wording recognized can vary. Some commands require the
corresponding application or Linux utility to be installed.

## Configuration Notes

-   The voice engine is configured in `voice_engine.py`.
-   The current speech recognition implementation uses Google's online
    recognition service and therefore needs internet access.
-   The default weather city in the GUI command handler is Hyderabad
    when no city is specified.
-   Application launching depends on the executable being installed and
    available on the system `PATH`.
-   System volume commands depend on `pactl` and a compatible audio
    server.

## Troubleshooting

### Microphone is not detected

Check that the microphone is connected and available to Linux. Install
the PortAudio development package if PyAudio cannot be installed:

``` bash
sudo apt install portaudio19-dev
```

Test the microphone using the project's `test_mic.py` script, if
included.

### Speech recognition fails

Google speech recognition requires an internet connection. Check
connectivity and try speaking clearly in a quiet environment.

### No speech output

Check that eSpeak NG is installed:

``` bash
sudo apt install espeak-ng libespeak1
```

### Volume commands do not work

Check whether `pactl` is available and whether the system audio server
is running:

``` bash
which pactl
pactl info
```

### A desktop application does not open

Confirm that the application is installed and that its executable is
available:

``` bash
which firefox
```

## Limitations

-   Online speech recognition and online information services require
    internet access.
-   Speech recognition accuracy depends on microphone quality,
    background noise, and pronunciation.
-   The application launcher supports a predefined list of applications.
-   File search is filename-based and searches the user's home
    directory; it is not a full desktop indexing service.
-   The current assistant responds to supported commands and is not yet
    a general-purpose conversational AI model.
-   Linux-specific functions such as volume control and application
    launching may need changes on Windows or macOS.

## Future Enhancements

Possible future improvements include:

-   Wake-word activation (for example, "Hey JARVIS").
-   Offline speech recognition.
-   AI-powered multi-turn conversations.
-   A modernized GUI with animated audio visualization.
-   Persistent chat history and settings using SQLite.
-   More desktop automation features.
-   Improved logging, error handling, and automated tests.
-   Packaging as a standalone Linux desktop application.

These are planned enhancements and are not represented as completed
features in the current version.

## Security and Privacy

-   Voice recognition is sent to Google's speech recognition service by
    the current implementation.
-   Online weather, Wikipedia, and RSS requests contact external
    services.
-   Do not use the assistant to execute untrusted commands or expose
    confidential information.
-   Review the code before granting the application access to personal
    files or system controls.

## Author

**Project:** JARVIS -- AI Desktop Voice Assistant\
**Language:** Python\
**Platform:** Linux Mint

Add your name, college, department, and academic details here before
submitting if required by your institution.

## License

Choose a license before publishing this repository. For example, you may
use the MIT License by adding a `LICENSE` file containing the official
MIT license text.
