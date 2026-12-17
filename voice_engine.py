
import speech_recognition as sr
import pyttsx3


class VoiceEngine:

    def __init__(self):

        self.recognizer = sr.Recognizer()

        self.engine = pyttsx3.init()

        # Soft female voice settings
        self.engine.setProperty("rate", 145)
        self.engine.setProperty("volume", 0.85)

        # Female English voice
        self.engine.setProperty("voice", "english+f3")

    def speak(self, text):

        print("JARVIS:", text)

        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):

        with sr.Microphone() as source:

            print("\nJARVIS is listening...")

            self.recognizer.adjust_for_ambient_noise(
                source, duration=0.8
            )

            try:

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=8
                )

                print("Recognizing your voice...")

                command = self.recognizer.recognize_google(
                    audio,
                    language="en-IN"
                )

                print("You:", command)

                return command.lower()

            except sr.WaitTimeoutError:

                print("No speech detected.")
                return None

            except sr.UnknownValueError:

                self.speak("Sorry, I could not understand.")
                return None

            except sr.RequestError:

                self.speak("Speech recognition service is unavailable.")
                return None

            except Exception as error:

                print("Microphone error:", error)
                return None

