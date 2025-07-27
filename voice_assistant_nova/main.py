import datetime
import webbrowser
import pyttsx3
import speech_recognition as sr
from config import WAKE_WORD, VOICE_ASSISTANT_NAME
from modules.command_processor import process_command
from modules.speech_output import speak

def wish_me():
    """Greets the user based on the time of day."""
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak(f"I am {VOICE_ASSISTANT_NAME}. How can I help you today?")

def take_command():
    """Listens for user input and returns it as text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query.lower()
    except Exception as e:
        print(e)
        speak("Sorry, I didn't get that. Please say that again.")
        return "None"

def main():
    """Main function to run the voice assistant."""
    wish_me()
    while True:
        query = take_command()

        if WAKE_WORD in query:
            query = query.replace(WAKE_WORD, "").strip()
            process_command(query)

if __name__ == "__main__":
    main()
