import os
from modules.speech_output import speak

def open_application(query):
    """Opens an application based on the user's command."""
    app_name = query.replace("open", "").strip()
    try:
        os.startfile(app_name)
        speak(f"Opening {app_name}")
    except Exception as e:
        print(e)
        speak(f"Sorry, I couldn't open {app_name}")

def restart_system():
    """Restarts the computer."""
    speak("Restarting the system.")
    os.system("shutdown /r /t 1")

def open_folder(query):
    """Opens a folder based on the user's command."""
    folder_name = query.replace("open", "").strip()
    try:
        os.startfile(folder_name)
        speak(f"Opening {folder_name}")
    except Exception as e:
        print(e)
        speak(f"Sorry, I couldn't open {folder_name}")
