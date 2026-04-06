# Jarvis Voice Assistant 🗣️🤖

**Jarvis** হলো একটি Python ভিত্তিক personal voice assistant, যা তোমার PC control করতে, commands execute করতে, এবং natural voice reply দিতে পারে।  

এই project-এ তুমি পাবো:  
- Online + Offline TTS (Text-to-Speech)  
- Speech recognition (voice command)  
- PC automation: Open/Close apps, Auto-type, Shutdown, Restart, Sleep  
- Memory system (last command tracking)  
- ML-based intent recognition (future ready)  

---

## Features 🔥

- **Speech Recognition**:  
  Jarvis তোমার voice শুনে command বোঝে।  

- **Offline Voice (pyttsx3)**:  
  Low-latency, basic offline voice for instant reply.  

- **Online Voice (Edge TTS)**:  
  Natural, neural voices with Bangla/English support.  

- **PC Automation**:  
  - Open apps (Notepad, Chrome, VS Code)  
  - Close apps  
  - Fill input automatically  
  - Shutdown, Restart, Sleep  

- **Memory System**:  
  Jarvis স্মরণ রাখে শেষ command বা task।  

- **ML Intent System**:  
  JSON-based intents (greeting, time, youtube, etc.)  
  সহজে নতুন commands add করা যাবে।  

---

## Requirements ⚡

- Python 3.10+  
- Packages:  
```bash
pip install pyttsx3 speechrecognition edge-tts pyautogui asyncio