from pathlib import Path
from modules.file_search import FileSearch
import shutil
import subprocess
import re

from voice_engine import VoiceEngine
from assistant import Assistant
from modules.reminders import ReminderManager


# Initialize JARVIS
file_search = FileSearch()
jarvis = VoiceEngine()
assistant = Assistant()
reminder_manager = ReminderManager()


jarvis.speak("Hello! I am Jarvis. How may I help you today?")


while True:

    command = jarvis.listen()

    if command is None:
        continue

    # GREETING
    elif "hello" in command or "hi jarvis" in command:
        jarvis.speak("Hello! It's lovely to hear from you.")

    # WEATHER
    elif "weather" in command:

        city = command.replace("weather", "")
        city = city.replace("in", "").strip()

        if not city:
            city = "Hyderabad"

        response = assistant.get_weather(city)
        jarvis.speak(response)

    # WIKIPEDIA
    elif (
        "wikipedia" in command
        or "who is" in command
        or "what is" in command
    ):

        topic = command.replace("wikipedia", "")
        topic = topic.replace("search", "")
        topic = topic.replace("who is", "")
        topic = topic.replace("what is", "")
        topic = topic.strip()

        if topic:
            response = assistant.wikipedia_search(topic)
            jarvis.speak(response)
        else:
            jarvis.speak("Please tell me what to search.")

    # NEWS
    elif "news" in command or "headlines" in command:

        response = assistant.get_news()
        jarvis.speak(response)

    # ADD REMINDER
    elif "remind me to" in command:

        match = re.search(
            r"remind me to (.+?) in (\d+) minutes?",
            command
        )

        if match:
            message = match.group(1)
            minutes = int(match.group(2))

            response = reminder_manager.add_reminder(
                message, minutes
            )

            jarvis.speak(response)

        else:
            jarvis.speak(
                "Please say, remind me to study in 10 minutes."
            )

    # SET ALARM
    elif "set alarm for" in command:

        match = re.search(
            r"set alarm for (\d+) minutes?",
            command
        )

        if match:
            minutes = int(match.group(1))

            response = reminder_manager.set_alarm(minutes)
            jarvis.speak(response)

        else:
            jarvis.speak(
                "Please specify the alarm duration in minutes."
            )

    # SHOW REMINDERS
    elif "show reminders" in command:

        response = reminder_manager.list_reminders()
        jarvis.speak(response)

    # CANCEL REMINDERS
    elif "cancel all reminders" in command:

        response = reminder_manager.cancel_all()
        jarvis.speak(response)

     # VOLUME CONTROL
    elif "increase volume" in command:
        subprocess.run(["pactl", "set-sink-volume", "@DEFAULT_SINK@", "+10%"])
        jarvis.speak("Certainly. Increasing the volume.")

    elif "decrease volume" in command:
        subprocess.run(["pactl", "set-sink-volume", "@DEFAULT_SINK@", "-10%"])
        jarvis.speak("Certainly. Decreasing the volume.")

    elif "mute volume" in command or "mute" == command:
        subprocess.run(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "1"])
        jarvis.speak("Volume muted.")

    elif "unmute volume" in command or "unmute" == command:
        subprocess.run(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "0"])
        jarvis.speak("Volume restored.")

    elif "set volume to" in command:
        import re

        match = re.search(r"set volume to (\d+)", command)

        if match:
            volume = max(0, min(100, int(match.group(1))))

            subprocess.run([
                "pactl", "set-sink-volume",
                "@DEFAULT_SINK@", f"{volume}%"
            ])

            jarvis.speak(f"Volume set to {volume} percent.")

 
    # APPLICATION LAUNCHER
    elif command.startswith("open ") or command.startswith("launch "):

        app_name = command.replace("open ", "", 1)
        app_name = app_name.replace("launch ", "", 1).strip()

        applications = {
            "firefox": "firefox",
            "browser": "firefox",
            "file manager": "nemo",
            "files": "nemo",
            "terminal": "gnome-terminal",
            "text editor": "xed",
            "editor": "xed",
            "calculator": "gnome-calculator",
            "code": "code",
            "visual studio code": "code",
            "libreoffice": "libreoffice",
            "vlc": "vlc"
        }

        app_command = applications.get(app_name)

        if app_command and shutil.which(app_command):

            subprocess.Popen([app_command])
            jarvis.speak(f"Certainly. Opening {app_name}.")

        else:
            jarvis.speak(
                f"Sorry, {app_name} is not installed or I don't recognize it."
            )

    # FILE SEARCH
    elif "search file" in command:

        filename = command.replace("search file", "").strip()

        if filename:

            results = file_search.search_file(filename)

            if results:

                jarvis.speak(
                    f"I found {len(results)} matching files."
                )

                for index, path in enumerate(results, start=1):
                    print(f"{index}. {path}")

                file_search.open_file(results[0])

            else:
                jarvis.speak("Sorry, I could not find that file.")

        else:
            jarvis.speak("Please tell me the file name.")

    # OPEN DOWNLOADS
    elif "open downloads" in command:

        downloads = Path.home() / "Downloads"

        if downloads.exists():
            subprocess.Popen(["xdg-open", str(downloads)])
            jarvis.speak("Opening your Downloads folder.")
        else:
            jarvis.speak("Downloads folder was not found.")

  # HOW ARE YOU
    elif "how are you" in command:

        jarvis.speak(
            "I am doing wonderfully. Thank you for asking."
        )

    # EXIT
    elif "stop" in command or "exit" in command:

        jarvis.speak(
            "Goodbye! Take care and have a wonderful day."
        )
        break

    # UNKNOWN COMMAND
    else:

        jarvis.speak(
            "I'm sorry, I don't know how to do that yet."
        )

