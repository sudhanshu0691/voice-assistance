import requests
import wolframalpha
import randfacts
import pyjokes
from modules.speech_output import speak
from apikeys import WOLFRAMALPHA_APP_ID, NEWS_API_KEY, OPENWEATHERMAP_API_KEY

def get_weather(query):
    """Gets the weather for a given location."""
    city = query.replace("temperature in", "").strip()
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHERMAP_API_KEY}&units=metric"
    try:
        res = requests.get(url)
        data = res.json()
        temp = data['main']['temp']
        weather_desc = data['weather'][0]['description']
        speak(f"The temperature in {city} is {temp} degrees Celsius with {weather_desc}.")
    except Exception as e:
        print(e)
        speak(f"Sorry, I couldn't get the weather for {city}")

def get_news():
    """Gets the latest news headlines."""
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    try:
        res = requests.get(url)
        data = res.json()
        articles = data['articles']
        speak("Here are the top news headlines:")
        for article in articles[:5]:
            speak(article['title'])
    except Exception as e:
        print(e)
        speak("Sorry, I couldn't get the news at the moment.")

def get_fact():
    """Tells a random fact."""
    speak(randfacts.get_fact())

def get_joke():
    """Tells a joke."""
    speak(pyjokes.get_joke())

def calculate(query):
    """Calculates a mathematical expression using WolframAlpha."""
    expression = query.replace("calculate", "").strip()
    client = wolframalpha.Client(WOLFRAMALPHA_APP_ID)
    try:
        res = client.query(expression)
        answer = next(res.results).text
        speak(f"The answer is {answer}")
    except Exception as e:
        print(e)
        speak("Sorry, I couldn't calculate that.")
