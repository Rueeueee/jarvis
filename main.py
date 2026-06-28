import speech_recognition as sr
import pyttsx3
import datetime

# Setup voice
engine = pyttsx3.init()
engine.setProperty('rate', 180)
engine.setProperty('volume', 1.0)

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-US')
        print(f"You: {query}")
        return query.lower()
    except:
        speak("Sorry, I didn't catch that.")
        return ""

def greet():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am Jarvis. How can I help you?")

# Main loop
greet()
while True:
    query = listen()
    if "hello" in query:
        speak("Hello! Good to hear you.")
    elif "time" in query:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")
    elif "stop" in query or "exit" in query:
        speak("Goodbye!")
        break
    elif query:
        speak("I heard you, but I am still learning!")