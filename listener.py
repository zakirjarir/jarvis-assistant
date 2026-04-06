import speech_recognition as sr

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source, duration=0.3)
        try:
            audio = r.listen(source, timeout=3, phrase_time_limit=4)
            command = r.recognize_google(audio, language="en-US")
            print("🧠 You:", command)
            return command.lower()
        except:
            return ""