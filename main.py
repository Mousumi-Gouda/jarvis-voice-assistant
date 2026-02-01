import speech_recognition as sr
import webbrowser
import pyttsx3             # Converts text to speech
import musicLibrary
import requests
from gtts import gTTS      # Google text to speech 
import pygame
import os
from xml.etree import ElementTree as ET    # For news
# pip install pocketsphinx  -- not used, instead of this google audio is used

recognizer = sr.Recognizer()    # recognizer is a class which helps in taking the speech recognizer functionality
engine = pyttsx3.init()           # initializing pyttsx3

pygame.mixer.init() 

# def speak_old(text):
#     engine.say(text)
#     engine.runAndWait()    # uses pyttsx3

def speak(text):
    print("Jarvis:", text)

    tts = gTTS(text)
    tts.save("temp.mp3")

    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    # IMPORTANT: fully release the file
    pygame.mixer.music.stop()
    pygame.mixer.music.unload()
    pygame.mixer.quit()

    # Small delay so Windows releases file handle
    import time
    time.sleep(0.3)

    os.remove("temp.mp3")

    # Re-initialize mixer for next use
    pygame.mixer.init()

def aiProcess(command):
    try:
        response = requests.post(
            "http://127.0.0.1:1234/v1/chat/completions",
            headers={"Content-Type": "application/json"},
            json={
                "model": "phi-3-mini-4k-instruct",
                "messages": [
                    {"role": "user", "content": command}
                ],
                "temperature": 0.7,
                "max_tokens": 200,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    except Exception as e:
        print("AI ERROR:", e)
        return "Local AI failed."


def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        rss_url = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"

        try:
            r = requests.get(rss_url)
            if r.status_code != 200:
                speak("Unable to fetch news")
                return

            root = ET.fromstring(r.content)

            items = root.findall(".//item")

            if not items:
                speak("No news found")
                return

            speak("Here are the top headlines")

            for item in items[:5]:
                title = item.find("title").text
                speak(title)

        except Exception as e:
            print("RSS Error:", e)
            speak("Error fetching news")


    else:
        # Let openai handle the request
        output = aiProcess(c)
        speak(output)


if __name__ == "__main__":
    speak("Initializing Jarvis...")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()

        print("Recognizing...")    
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening...")
                audio = r.listen(source, timeout=3, phrase_time_limit=5) 
            word = r.recognize_google(audio)        # recognize speech using google recognizer
            if(word.lower() == "jarvis"):
                speak("Ya")

                # Listen for command
                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    print("Jarvis Active...")
                    audio = r.listen(source)
                command = r.recognize_google(audio) 

                processCommand(command)


        except Exception as e:
            print("Error; {0}".format(e))

