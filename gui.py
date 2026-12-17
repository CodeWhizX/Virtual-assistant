
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import threading
import queue
import subprocess
import shutil
import re
from pathlib import Path

from voice_engine import VoiceEngine
from assistant import Assistant
from modules.reminders import ReminderManager
from modules.file_search import FileSearch


class JarvisGUI:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("JARVIS - AI Desktop Assistant")
        self.root.geometry("1000x650")
        self.root.configure(bg="#0b1020")
        self.root.minsize(800, 550)

        self.listening = False
        self.voice_thread = None
        self.jarvis = None

        self.ui_queue = queue.Queue()

        # Initialize assistant modules
        self.assistant = Assistant()
        self.reminders = ReminderManager()
        self.file_search = FileSearch()

        # Create GUI components
        self.create_header()
        self.create_dashboard()

        # Create buttons before expandable chat area
        self.create_controls()
        self.create_chat_area()

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_window
        )

        self.process_ui_queue()

    # ---------------- HEADER ----------------

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#111a30",
            height=75
        )
        header.pack(fill="x")

        tk.Label(
            header,
            text="J.A.R.V.I.S",
            font=("Arial", 24, "bold"),
            fg="#48dfff",
            bg="#111a30"
        ).pack(side="left", padx=30, pady=15)

        self.status = tk.Label(
            header,
            text="● SYSTEM ONLINE",
            font=("Arial", 11, "bold"),
            fg="#00ff9d",
            bg="#111a30"
        )
        self.status.pack(side="right", padx=30)

    # ---------------- DASHBOARD ----------------

    def create_dashboard(self):

        dashboard = tk.Frame(
            self.root,
            bg="#0b1020"
        )
        dashboard.pack(fill="x", padx=25, pady=15)

        cards = [
            ("VOICE ENGINE", "READY"),
            ("AI ASSISTANT", "ACTIVE"),
            ("SYSTEM", "LINUX MINT")
        ]

        for column, (heading, value) in enumerate(cards):

            card = tk.Frame(
                dashboard,
                bg="#17233c",
                padx=25,
                pady=15
            )

            card.grid(
                row=0,
                column=column,
                padx=8,
                sticky="nsew"
            )

            dashboard.grid_columnconfigure(
                column,
                weight=1
            )

            tk.Label(
                card,
                text=heading,
                fg="#91a7c7",
                bg="#17233c",
                font=("Arial", 10, "bold")
            ).pack()

            tk.Label(
                card,
                text=value,
                fg="#48dfff",
                bg="#17233c",
                font=("Arial", 15, "bold")
            ).pack(pady=8)

    # ---------------- BUTTONS ----------------

    def create_controls(self):

        controls = tk.Frame(
            self.root,
            bg="#0b1020"
        )

        # Reserve space at the bottom for controls
        controls.pack(
            side="bottom",
            fill="x",
            padx=25,
            pady=15
        )

        self.listen_button = tk.Button(
            controls,
            text="START LISTENING",
            font=("Arial", 12, "bold"),
            bg="#087ea4",
            fg="white",
            activebackground="#086b8b",
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=12,
            command=self.toggle_listening
        )

        self.listen_button.pack(side="left")

        tk.Button(
            controls,
            text="CLEAR CHAT",
            font=("Arial", 10, "bold"),
            bg="#263653",
            fg="white",
            activebackground="#354b70",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=12,
            command=self.clear_chat
        ).pack(side="right")

    # ---------------- CHAT AREA ----------------

    def create_chat_area(self):

        frame = tk.Frame(
            self.root,
            bg="#0b1020"
        )

        # Chat uses only the remaining window space
        frame.pack(
            side="top",
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )

        tk.Label(
            frame,
            text="CONVERSATION HISTORY",
            font=("Arial", 12, "bold"),
            fg="#48dfff",
            bg="#0b1020"
        ).pack(anchor="w", pady=8)

        self.chat = scrolledtext.ScrolledText(
            frame,
            bg="#111a30",
            fg="#e5f0ff",
            insertbackground="white",
            font=("Arial", 11),
            relief="flat",
            wrap="word"
        )

        self.chat.pack(
            fill="both",
            expand=True
        )

        self.add_message(
            "JARVIS",
            "Hello! I am Jarvis. Your assistant is ready."
        )

    # ---------------- CHAT MESSAGES ----------------

    def add_message(self, sender, message):

        current_time = datetime.now().strftime("%I:%M %p")

        self.chat.insert(
            tk.END,
            f"\n[{current_time}] {sender}: {message}\n"
        )

        self.chat.see(tk.END)

    def show_message(self, sender, message):

        self.ui_queue.put(
            ("message", sender, str(message))
        )

    # ---------------- SPEECH ----------------

    def speak(self, message):

        self.show_message(
            "JARVIS",
            message
        )

        if self.jarvis:
            self.jarvis.speak(str(message))

    # ---------------- UI MESSAGE QUEUE ----------------

    def process_ui_queue(self):

        try:

            while True:

                event = self.ui_queue.get_nowait()

                event_type = event[0]

                if event_type == "message":

                    _, sender, message = event

                    self.add_message(
                        sender,
                        message
                    )

                elif event_type == "finished":

                    self.reset_listening_button()

                elif event_type == "close":

                    self.root.destroy()
                    return

        except queue.Empty:
            pass

        if self.root.winfo_exists():

            self.root.after(
                100,
                self.process_ui_queue
            )

    # ---------------- START / STOP LISTENING ----------------

    def toggle_listening(self):

        if not self.listening:

            self.listening = True

            self.listen_button.config(
                text="STOP LISTENING",
                bg="#b52d45"
            )

            self.status.config(
                text="● LISTENING",
                fg="#00ff9d"
            )

            self.voice_thread = threading.Thread(
                target=self.listen_loop,
                daemon=True
            )

            self.voice_thread.start()

        else:

            self.listening = False

            self.listen_button.config(
                text="START LISTENING",
                bg="#087ea4"
            )

            self.status.config(
                text="● SYSTEM ONLINE",
                fg="#00ff9d"
            )

            self.show_message(
                "JARVIS",
                "Stopping listening..."
            )

    # ---------------- VOICE WORKER ----------------

    def listen_loop(self):

        try:

            # Initialize voice engine in this worker thread
            self.jarvis = VoiceEngine()

            self.speak(
                "Hello! I am Jarvis. How can I help you?"
            )

            while self.listening:

                command = self.jarvis.listen()

                if command and self.listening:

                    self.show_message(
                        "YOU",
                        command
                    )

                    self.handle_command(
                        command.lower()
                    )

        except Exception as error:

            self.show_message(
                "ERROR",
                str(error)
            )

        finally:

            self.listening = False

            self.ui_queue.put(
                ("finished",)
            )

    # ---------------- RESET LISTENING BUTTON ----------------

    def reset_listening_button(self):

        self.listening = False

        self.listen_button.config(
            text="START LISTENING",
            bg="#087ea4"
        )

        self.status.config(
            text="● SYSTEM ONLINE",
            fg="#00ff9d"
        )

    # ---------------- COMMAND HANDLER ----------------

    def handle_command(self, command):

        # GREETING
        if "hello" in command or "hi jarvis" in command:

            self.speak(
                "Hello! It is lovely to hear from you."
            )

        # WEATHER
        elif "weather" in command:

            city = re.sub(
                r"^(what is the )?weather( in)?",
                "",
                command
            ).strip()

            if not city:
                city = "Hyderabad"

            response = self.assistant.get_weather(city)

            self.speak(response)

        # WIKIPEDIA
        elif (
            "wikipedia" in command
            or "who is" in command
            or "what is" in command
        ):

            topic = command

            for phrase in [
                "wikipedia",
                "search",
                "who is",
                "what is"
            ]:

                topic = topic.replace(
                    phrase,
                    ""
                )

            topic = topic.strip()

            if topic:

                self.speak(
                    self.assistant.wikipedia_search(topic)
                )

            else:

                self.speak(
                    "Please tell me what to search."
                )

        # TECHNOLOGY NEWS
        elif "news" in command or "headlines" in command:

            self.speak(
                self.assistant.get_news()
            )

        # ADD REMINDER
        elif "remind me to" in command:

            match = re.search(
                r"remind me to (.+?) in (\d+) minutes?",
                command
            )

            if match:

                message = match.group(1)
                minutes = int(match.group(2))

                self.speak(
                    self.reminders.add_reminder(
                        message,
                        minutes
                    )
                )

            else:

                self.speak(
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

                self.speak(
                    self.reminders.set_alarm(minutes)
                )

            else:

                self.speak(
                    "Please specify the alarm duration."
                )

        # SHOW REMINDERS
        elif "show reminders" in command:

            self.speak(
                self.reminders.list_reminders()
            )

        # CANCEL REMINDERS
        elif "cancel all reminders" in command:

            self.speak(
                self.reminders.cancel_all()
            )

        # INCREASE VOLUME
        elif "increase volume" in command:

            subprocess.run([
                "pactl",
                "set-sink-volume",
                "@DEFAULT_SINK@",
                "+10%"
            ])

            self.speak(
                "Increasing the volume."
            )

        # DECREASE VOLUME
        elif "decrease volume" in command:

            subprocess.run([
                "pactl",
                "set-sink-volume",
                "@DEFAULT_SINK@",
                "-10%"
            ])

            self.speak(
                "Decreasing the volume."
            )

        # MUTE
        elif "mute volume" in command or command == "mute":

            subprocess.run([
                "pactl",
                "set-sink-mute",
                "@DEFAULT_SINK@",
                "1"
            ])

            self.speak(
                "Volume muted."
            )

        # UNMUTE
        elif "unmute volume" in command or command == "unmute":

            subprocess.run([
                "pactl",
                "set-sink-mute",
                "@DEFAULT_SINK@",
                "0"
            ])

            self.speak(
                "Volume restored."
            )

        # SET VOLUME
        elif "set volume to" in command:

            match = re.search(
                r"set volume to (\d+)",
                command
            )

            if match:

                volume = max(
                    0,
                    min(100, int(match.group(1)))
                )

                subprocess.run([
                    "pactl",
                    "set-sink-volume",
                    "@DEFAULT_SINK@",
                    f"{volume}%"
                ])

                self.speak(
                    f"Volume set to {volume} percent."
                )

        # OPEN DOWNLOADS
        elif "open downloads" in command:

            downloads = Path.home() / "Downloads"

            if downloads.exists():

                subprocess.Popen([
                    "xdg-open",
                    str(downloads)
                ])

                self.speak(
                    "Opening Downloads."
                )

            else:

                self.speak(
                    "Downloads folder was not found."
                )

        # SEARCH FILES
        elif "search file" in command:

            filename = command.replace(
                "search file",
                "",
                1
            ).strip()

            if filename:

                results = self.file_search.search_file(
                    filename
                )

                if results:

                    self.speak(
                        f"I found {len(results)} matching files."
                    )

                    for index, path in enumerate(
                        results,
                        start=1
                    ):

                        self.show_message(
                            "FILE",
                            f"{index}. {path}"
                        )

                    self.file_search.open_file(
                        results[0]
                    )

                else:

                    self.speak(
                        "I could not find that file."
                    )

            else:

                self.speak(
                    "Please tell me the file name."
                )

        # APPLICATION LAUNCHER
        elif (
            command.startswith("open ")
            or command.startswith("launch ")
        ):

            app_name = command.split(
                " ",
                1
            )[1].strip()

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

            app_command = applications.get(
                app_name
            )

            if (
                app_command
                and shutil.which(app_command)
            ):

                subprocess.Popen([
                    app_command
                ])

                self.speak(
                    f"Opening {app_name}."
                )

            else:

                self.speak(
                    f"Sorry, I cannot find {app_name}."
                )

        # HOW ARE YOU
        elif "how are you" in command:

            self.speak(
                "I am doing wonderfully. Thank you for asking."
            )

        # STOP LISTENING
        elif (
            "stop listening" in command
            or command == "stop"
        ):

            self.listening = False

            self.speak(
                "Listening stopped. I am here when you need me."
            )

        # EXIT JARVIS
        elif (
            "exit jarvis" in command
            or "close jarvis" in command
        ):

            self.listening = False

            self.speak(
                "Goodbye. Have a wonderful day."
            )

            self.ui_queue.put(
                ("close",)
            )

        # UNKNOWN COMMAND
        else:

            self.speak(
                "I am sorry. I do not know how to do that yet."
            )

    # ---------------- CLEAR CHAT ----------------

    def clear_chat(self):

        self.chat.delete(
            "1.0",
            tk.END
        )

    # ---------------- CLOSE WINDOW ----------------

    def close_window(self):

        self.listening = False
        self.root.destroy()

    # ---------------- RUN APPLICATION ----------------

    def run(self):

        self.root.mainloop()


# ---------------- START JARVIS ----------------

if __name__ == "__main__":

    app = JarvisGUI()
    app.run()
