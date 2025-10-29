import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import time

# Initialize text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice
engine.setProperty('rate', 165)  # Slightly slower for formal tone
engine.setProperty('volume', 1.0)

def speak(text):
    print("KISHU:", text)
    engine.say(text)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good morning.")
    elif 12 <= hour < 18:
        speak("Good afternoon.")
    else:
        speak("Good evening.")
    speak("I am KISHU, your personal virtual assistant. How may I assist you today?")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-US')
        print(f"You said: {query}\n")
    except Exception:
        print("Sorry, I did not catch that.")
        return None
    return query.lower()

# Main logic
if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand()

        if query is None or query.strip() == "":
            continue

        # Respond to greetings or small talk
        if 'how are you' in query:
            speak("I am functioning optimally, thank you for asking.")
        
        elif 'thank you' in query or 'thanks' in query:
            speak("You're most welcome. It is my pleasure to assist you.")

        elif 'wikipedia' in query:
            speak('Searching Wikipedia. Please wait.')
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia:")
                speak(results)
            except Exception:
                speak("I apologize, but I could not find relevant information on that topic.")

        elif 'open youtube' in query:
            speak("Certainly. Opening YouTube now.")
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            speak("Of course. Launching Google.")
            webbrowser.open("https://www.google.com")
            
        elif 'open zoom' in query:
            speak("Opening Zoom meetings page.")
            webbrowser.open("https://us05web.zoom.us/meeting#/upcoming")

        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The current time is {strTime}")

        elif 'open notepad' in query:
            speak("Opening Notepad for you.")
            os.system("notepad.exe")

        elif 'exit' in query or 'quit' in query:
            speak("It was a pleasure assisting you. Have a wonderful day.")
            break

        time.sleep(1)
