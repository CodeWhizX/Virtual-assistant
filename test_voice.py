import pyttsx3

engine = pyttsx3.init()

engine.setProperty("rate", 140)
engine.setProperty("volume", 0.85)
engine.setProperty("voice", "english+f2")

engine.say("Hello! I am Jarvis. Your voice assistant is ready.")
engine.runAndWait()

print("Voice test completed successfully.")
