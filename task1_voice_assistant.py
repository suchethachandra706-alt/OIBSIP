"""Task 1 - Voice Assistant (Beginner tier)
Install: pip install SpeechRecognition pyttsx3 PyAudio
"""
import datetime
import webbrowser
from urllib.parse import urlencode

import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()
recognizer = sr.Recognizer()


def speak(text):
    """Text-to-speech feedback for every response."""
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()


def listen():
    """Capture one spoken phrase from the microphone and return it as text."""
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            return ""
    try:
        text = recognizer.recognize_google(audio).lower()
        print(f"You: {text}")
        return text
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Could you repeat?")
    except sr.RequestError:
        speak("Speech service is unavailable. Check your internet connection.")
    return ""


def handle(command):
    """Return False when the assistant should stop."""
    if "hello" in command:
        speak("Hello! How can I help you today?")
    elif "time" in command:
        speak("The time is " + datetime.datetime.now().strftime("%I:%M %p"))
    elif "date" in command:
        speak("Today is " + datetime.datetime.now().strftime("%A, %B %d, %Y"))
    elif "search" in command:
        topic = command.split("search", 1)[1].replace("for", "", 1).strip()
        if topic:
            speak(f"Searching the web for {topic}")
            url = "https://www.google.com/search?" + urlencode({"q": topic})
            if not webbrowser.open_new_tab(url):
                speak("I couldn't open a browser. Check your default browser settings.")
        else:
            speak("What would you like me to search for?")
    elif any(w in command for w in ("exit", "quit", "stop", "goodbye")):
        speak("Goodbye!")
        return False
    else:
        speak("I can tell the time, the date, search the web, or say hello.")
    return True


def main():
    speak("Voice assistant started. Say hello, ask the time or date, or say search for something.")
    running = True
    while running:
        command = listen()
        if command:
            running = handle(command)


if __name__ == "__main__":
    main()
