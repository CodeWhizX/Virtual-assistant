import speech_recognition as sr

recognizer = sr.Recognizer()

print("JARVIS: Initializing microphone...")

try:
    with sr.Microphone() as source:

        print("Microphone detected.")
        print("Adjusting background noise...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        print("Please speak now...")

        audio = recognizer.listen(
            source,
            timeout=10,
            phrase_time_limit=5
        )

    print("Recognizing your voice...")

    command = recognizer.recognize_google(
        audio,
        language="en-IN"
    )

    print("You said:", command)

except sr.WaitTimeoutError:
    print("No speech detected.")

except sr.UnknownValueError:
    print("Could not understand your speech.")

except sr.RequestError as error:
    print("Google recognition error:", error)

except Exception as error:
    print("Microphone error:", error)
