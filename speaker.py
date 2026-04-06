import pyttsx3
import platform
import os
import asyncio
import edge_tts
from utils import is_online

engine = pyttsx3.init()
engine.setProperty('rate', 117)
engine.setProperty('volume', 1.0)

def speak_offline(text):
    print("💬 Offline:", text)
    engine.say(text)
    engine.runAndWait()

async def speak_online(text, lang="en"):
    voice = "en-US-JennyNeural" if lang=="en" else "bn-BD-NabanitaNeural"
    file = "voice.mp3"
    comm = edge_tts.Communicate(text, voice)
    await comm.save(file)
    if platform.system() == "Linux":
        os.system(f"mpg123 {file}")
    elif platform.system() == "Windows":
        os.system(f"start {file}")
    else:
        os.system(f"afplay {file}")
    try: os.remove(file)
    except: pass

def speak(text, lang="en"):
    if is_online():
        try: asyncio.run(speak_online(text, lang))
        except: speak_offline(text)
    else:
        speak_offline(text)