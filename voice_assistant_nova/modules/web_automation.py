import webbrowser
import wikipedia
from selenium import webdriver
from modules.speech_output import speak

def search_google(query):
    """Searches Google for the given query."""
    speak(f"Searching Google for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")

def search_youtube(query):
    """Searches YouTube for the given query and plays the first video."""
    speak(f"Searching YouTube for {query}")
    query = query.replace("play", "").replace("video", "").replace("music", "").strip()
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

def search_wikipedia(query):
    """Searches Wikipedia for the given query and reads a summary."""
    speak(f"Searching Wikipedia for {query}")
    query = query.replace("information", "").strip()
    try:
        results = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia")
        speak(results)
    except Exception as e:
        print(e)
        speak(f"Sorry, I couldn't find any information on {query}")
