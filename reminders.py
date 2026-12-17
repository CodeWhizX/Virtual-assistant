
import re
import threading
import subprocess
from datetime import datetime, timedelta


class ReminderManager:

    def __init__(self):
        self.reminders = []

    def add_reminder(self, message, minutes):
        if minutes <= 0:
            return "Please specify a time greater than zero."

        reminder_time = datetime.now() + timedelta(minutes=minutes)

        timer = threading.Timer(
            minutes * 60,
            self.notify,
            args=(message,)
        )

        timer.daemon = True
        timer.start()

        self.reminders.append({
            "message": message,
            "time": reminder_time,
            "timer": timer
        })

        return (
            f"Certainly! I'll remind you to {message} "
            f"in {minutes} minutes."
        )

    def set_alarm(self, minutes):
        return self.add_reminder("Your alarm is ringing", minutes)

    def notify(self, message):
        try:
            subprocess.run(
                ["notify-send", "JARVIS Reminder", message],
                timeout=5
            )
        except Exception as error:
            print("Notification error:", error)

        # Use a separate speech engine for the timer thread.
        try:
            import pyttsx3

            engine = pyttsx3.init()
            engine.setProperty("rate", 145)
            engine.setProperty("volume", 0.85)
            engine.setProperty("voice", "english+f3")
            engine.say("Excuse me. " + message)
            engine.runAndWait()
            engine.stop()

        except Exception as error:
            print("Speech notification error:", error)

        print("JARVIS reminder:", message)

    def list_reminders(self):
        if not self.reminders:
            return "You don't have any reminders scheduled."

        messages = []

        for reminder in self.reminders:
            if reminder["timer"].is_alive():
                time_text = reminder["time"].strftime("%I:%M %p")
                messages.append(
                    reminder["message"] + " at " + time_text
                )

        if not messages:
            return "You don't have any active reminders."

        return "Your active reminders are: " + ". ".join(messages)

    def cancel_all(self):
        count = 0

        for reminder in self.reminders:
            if reminder["timer"].is_alive():
                reminder["timer"].cancel()
                count += 1

        self.reminders.clear()

        return f"I've cancelled {count} active reminders."
