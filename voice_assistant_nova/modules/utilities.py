import datetime
import random
from modules.speech_output import speak
from config import VOICE_ASSISTANT_NAME

def get_time():
    """Tells the current time."""
    str_time = datetime.datetime.now().strftime("%H:%M:%S")
    speak(f"The time is {str_time}")

def get_date():
    """Tells the current date."""
    today = datetime.date.today()
    speak(f"Today's date is {today}")

def play_game():
    """Plays a number guessing game."""
    speak("I'm thinking of a number between 1 and 10. Can you guess it?")
    number = random.randint(1, 10)
    attempts = 0
    while True:
        try:
            guess = int(take_command())
            attempts += 1
            if guess < number:
                speak("Too low.")
            elif guess > number:
                speak("Too high.")
            else:
                speak(f"You got it! It took you {attempts} attempts.")
                break
        except Exception as e:
            print(e)
            speak("Please say a number.")

def quit_app():
    """Exits the application."""
    speak("Goodbye!")
    exit()

def tell_name():
    """Tells the voice assistant's name."""
    speak(f"My name is {VOICE_ASSISTANT_NAME}")

def take_command():
    """Placeholder for the take_command function."""
    # This function will be properly implemented in the main file
    # For now, it will just return a hardcoded value for testing
    return "5"
