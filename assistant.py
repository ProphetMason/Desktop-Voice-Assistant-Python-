import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
import random

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Configure voice rate
engine.setProperty('rate', 170)

def speak(text):
    """
    Convert text to speech
    """
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen_command():
    """
    Listen to microphone and return voice command
    """
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)

        try:
            audio = recognizer.listen(source, timeout=5)
        except:
            return ""

    try:
        command = recognizer.recognize_google(audio)
        command = command.lower()

        print(f"You said: {command}")
        return command

    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return ""

    except sr.RequestError:
        speak("Internet connection issue.")
        return ""

def open_google():
    speak("Opening Google")
    webbrowser.open("https://www.google.com")

def open_youtube():
    speak("Opening YouTube")
    webbrowser.open("https://www.youtube.com")

def tell_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The current time is {current_time}")

def play_music():
    music_folder = "music"

    try:
        songs = os.listdir(music_folder)

        if len(songs) == 0:
            speak("No music files found.")
            return

        song = random.choice(songs)

        song_path = os.path.join(music_folder, song)

        speak("Playing music")
        os.startfile(song_path)

    except Exception as e:
        print(e)
        speak("Unable to play music.")

def activate_assistant():
    """
    Wake word activation
    """
    speak("Say 'Hello Assistant' to activate me")

    while True:
        command = listen_command()

        if "hello assistant" in command:
            speak("Voice assistant activated")
            run_assistant()

def run_assistant():

    while True:
        command = listen_command()

        if "open google" in command:
            open_google()

        elif "open youtube" in command:
            open_youtube()

        elif "time" in command:
            tell_time()

        elif "play music" in command:
            play_music()

        elif "exit" in command or "stop" in command:
            speak("Goodbye")
            break

        elif command != "":
            speak("Command not recognized")

if __name__ == "__main__":
    activate_assistant()
