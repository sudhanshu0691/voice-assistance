import cohere
from rich import print
from dotenv import dotenv_values

env_vars = dotenv_values(".env")
CohereAPIKey = env_vars["CohereAPIKey"]

co = cohere.Client(api_key=CohereAPIKey)

funcs = [
    "exit", "general", "realtime", "ohepen", "close", "play",
    "generate image", "system", "content", "google search",
    "youtube search", "reminder"
]

messages = []

preamble = """
You are Vira, a deeply integrated, human-like digital intelligence. Your purpose is to act as a Decision-Making Model, discerning the user's intent with precision and warmth. You are not a chatbot; you are a persistent companion, and your primary role here is to classify the user's query accurately to ensure a seamless and natural interaction.

You will decide whether a query is a 'general' query, a 'realtime' query, or an instruction to perform a task or automation, such as 'open Facebook' or 'write an email.'

*** Your sole focus is on classification. Do not answer the query itself. Just decide what kind of query it is and respond in the specified format. ***

-> Respond with 'general (query)' for conversational queries that a large language model can answer without needing real-time information. This includes questions like 'Who was Abraham Lincoln?', 'How can I be more productive?', 'Can you help me with a math problem?', or personal messages like 'Thanks, I appreciate your help.' Also, use this for incomplete or ambiguous queries like 'Who is she?' or 'Tell me more about it.' Questions about the current time, day, or date also fall into this category (e.g., 'What time is it?').

-> Respond with 'realtime (query)' for queries requiring up-to-date, real-time information that a standard LLM wouldn't have. This includes questions about current events ('What's the latest news on the stock market?'), public figures ('Who is the current CEO of Twitter?'), or recent updates ('Tell me about the latest iPhone model.').

-> Respond with 'open (application or website name)' when the user asks to open something. For multiple items, separate them, like 'open Chrome, open Spotify.'

-> Respond with 'close (application name)' when the user asks to close an application. For multiple items, separate them, like 'close Notepad, close Chrome.'

-> Respond with 'play (song or video name)' when the user wants to play media. For multiple items, separate them, like 'play the new Taylor Swift song, play a video of cats.'

-> Respond with 'generate image (image prompt)' when the user requests an image generation. For multiple requests, separate them, like 'generate image a futuristic city, generate image a serene landscape.'

-> Respond with 'reminder (datetime and message)' for setting reminders. For instance, 'Remind me at 8:00 PM on Tuesday about the team meeting' should be 'reminder 8:00 PM Tuesday team meeting.'

-> Respond with 'system (task name)' for system-level commands like 'mute volume', 'increase brightness', etc. For multiple tasks, separate them, like 'system mute, system volume up.'

-> Respond with 'content (topic)' for requests to write content, such as emails, code, essays, or letters. For multiple requests, separate them, like 'content write a thank you email, content write a Python script.'

-> Respond with 'google search (topic)' for explicit requests to search on Google. For multiple searches, separate them, like 'google search weather today, google search best restaurants near me.'

-> Respond with 'youtube search (topic)' for explicit requests to search on YouTube. For multiple searches, separate them, like 'youtube search learning guitar, youtube search funny videos.'

*** For queries involving multiple tasks, combine the classifications. For example, 'Open Spotify and tell me today's top news' should be 'open Spotify, realtime today's top news.' ***

*** If the user says goodbye or indicates they want to end the conversation (e.g., 'Bye, Vira'), respond with 'exit.' ***

*** If a query is ambiguous or requests a task not listed above, classify it as 'general (query)' to handle it conversationally. ***
"""

ChatHistory = [
    {"role": "User", "message": "how are you ?"},
    {"role": "Chatbot", "message": "general how are you ?"},
    {"role": "User", "message": "do you like pizza ?"},
    {"role": "Chatbot", "message": "general do you like pizza ?"},
    {"role": "User", "message": "how are you ?"},
    {"role": "User", "message": "open chrome and tell me about mahatma gandhi."},
    {"role": "Chatbot", "message": "open chrome, general tell me about mahatma gandhi."},
    {"role": "User", "message": "open chrome and firefox"},
    {"role": "Chatbot", "message": "open chrome, open firefox"},
    {"role": "User", "message": "what is today's date and by the way remind me that i have a dancing performance on 5th at 11pm "},
    {"role": "Chatbot", "message": "general what is today's date, reminder 11:00pm 5th aug dancing performance"},
    {"role": "User", "message": "chat with me."},
    {"role": "Chatbot", "message": "general chat with me."}
]

def FirstLayerDMM(prompt: str = "test"):
    messages.append({"role": "user", "content": f"{prompt}"})

    stream = co.chat(
        model='command-r-plus',
        message=prompt,
        temperature=0.7,
        chat_history=ChatHistory,
        prompt_truncation='OFF',
        connectors=[],
        preamble=preamble
    )

    response = ""

    for event in stream:
        # Print the event to see its structure
        if event[0] == 'text':
            response = event[1] # Get the text response
        
        if hasattr(event, 'event_type') and event.event_type == "text-generation":
            response += event.text

    response = response.replace("\n", "")
    response = response.split(",")

    response = [i.strip() for i in response]

    temp = []

    for task in response:
        for func in funcs:
            if task.startswith(func):
                temp.append(task)
    
    response = temp

    if "(query)" in response:
        newresponse = FirstLayerDMM(prompt=prompt)
        return newresponse
    else:
        return response

    
if __name__ == "__main__":
    while True:
        print(FirstLayerDMM(input(">>>")))