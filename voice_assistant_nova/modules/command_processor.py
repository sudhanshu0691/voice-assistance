from modules.speech_output import speak
from modules.system_commands import (
    open_application,
    restart_system,
    open_folder
)
from modules.web_automation import (
    search_google,
    search_youtube,
    search_wikipedia,
)
from modules.information_retrieval import (
    get_weather,
    get_news,
    get_fact,
    get_joke,
    calculate,
)
from modules.utilities import (
    get_time,
    get_date,
    play_game,
    quit_app,
    tell_name
)

def process_command(query):
    """Processes the user's command."""
    if 'information' in query:
        search_wikipedia(query)
    elif 'play' in query and ('video' in query or 'music' in query):
        search_youtube(query)
    elif 'news' in query:
        get_news()
    elif 'temperature' in query:
        get_weather(query)
    elif 'funny' in query or 'joke' in query:
        get_joke()
    elif 'fact' in query:
        get_fact()
    elif 'game' in query:
        play_game()
    elif 'restart the system' in query or 'reboot the system' in query:
        restart_system()
    elif 'open' in query:
        open_application(query)
    elif 'date' in query:
        get_date()
    elif 'time' in query:
        get_time()
    elif 'calculate' in query:
        calculate(query)
    elif 'name' in query:
        tell_name()
    elif 'exit' in query or 'end' in query or 'stop' in query:
        quit_app()
    else:
        search_google(query)
