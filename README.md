# 🎙 Jarvis Voice Assistant (Python)

A simple AI-powered voice assistant built using Python.  
It listens for the wake word **"Jarvis"** and can perform tasks like:

## 🧠 Project Overview

This project is a beginner-friendly AI voice assistant that combines speech recognition, automation, and AI-generated responses. It was built to explore how virtual assistants like Alexa or Google Assistant work at a basic level.

## 🚀 Features
- Voice recognition using Google Speech API
- Text-to-Speech responses
- Open websites (Google, YouTube, Facebook, LinkedIn)
- Play songs from a music library
- Fetch latest news headlines
- AI chat responses using a local model

## 🛠 Technologies Used
- Python
- SpeechRecognition
- gTTS (Google Text-to-Speech)
- Pygame (Audio playback)
- Requests (API calls)
- XML parsing for news

## ▶ How to Run

1. Install dependencies:
```bash
pip install -r requirements.txt 
```

2. Run the assistant:
```bash
python main.py 
```

3. Say **"Jarvis"** to activate and give commands.


## 🗣 Example Voice Commands

"Jarvis" – Activates the assistant  
"Open Google" – Opens Google in browser  
"Open YouTube" – Opens YouTube  
"Play lost sky" – Plays a song from music library  
"Tell me the news" – Reads latest headlines  
"What is artificial intelligence?" – AI response


## 📁 Project Structure
```
jarvis-voice-assistant/
│── main.py              # Main voice assistant logic
│── test_ai.py           # Script to test local AI API separately
│── musicLibrary.py      # Stores song links
│── requirements.txt     # Dependencies
│── README.md            # Documentation

```
## 🔌 AI Setup
This project connects to a locally running AI model at:

`http://127.0.0.1:1234/v1/chat/completions`

Make sure a local LLM server (like LM Studio or Ollama with OpenAI-compatible API).

**Model used:** phi-3-mini-4k-instruct

If the model is not running, Jarvis will respond with:
"Local AI failed."

## 📰 News Source
News headlines are fetched from the Times of India RSS feed.
An internet connection is required for this feature.

## ⚠️ Known Issues
- PyAudio may be difficult to install on Windows
- Requires internet for speech recognition and news
- AI feature only works if local model server is running
- Background noise may affect voice recognition

## 🔮 Future Improvements
Planned upgrades:
- Add graphical user interface (GUI)
- Add system control commands (volume, brightness)
- Add reminders and alarms
- Add more smart AI conversations
- Deploy as a desktop app

## 👩‍💻 Author

**Mousumi Gouda**  
Computer Science Student | Interested in AI, Security, Automation & Development