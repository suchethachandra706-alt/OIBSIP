# Task 1 - Voice Assistant (Beginner tier)

A Python voice assistant that listens to spoken commands and replies with speech.

## Features
- Captures voice input from the microphone (`speech_recognition`)
- Replies to "hello" with a greeting
- Tells the current time and date
- Searches the web for a spoken topic (opens the browser)
- Asks the user to repeat if speech is not understood
- Speaks every response (`pyttsx3`)

## Run
```bash
pip install -r requirements.txt
python task1_voice_assistant.py
```
Say: "hello", "what is the time", "what is the date", "search for python", "exit".

## Privacy
Audio from the microphone is sent to Google's free speech-recognition service for transcription. Nothing is saved to disk by this program.

## Demo
See [Task1_Demo.mp4](Task1_Demo.mp4).
