import os
import pyautogui
import webbrowser
import subprocess
import platform
from listener import listen
from speaker import speak
from intents.model import predict_intent
from memory import load_memory, save_memory
import time
import datetime

memory = load_memory()


def open_youtube():
    speak("Opening YouTube...")
    webbrowser.open("https://youtube.com")


def tell_time():
    now = datetime.datetime.now().strftime("%H:%M")
    speak(f"The time is {now}")


def shutdown_pc():
    speak("Shutting down PC...")
    if platform.system() == "Windows":
        os.system("shutdown /s /t 5")
    else:
        os.system("shutdown now")


def restart_pc():
    speak("Restarting PC...")
    if platform.system() == "Windows":
        os.system("shutdown /r /t 5")
    else:
        os.system("reboot")


def sleep_pc():
    speak("Putting PC to sleep...")
    if platform.system() == "Windows":
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    else:
        os.system("systemctl suspend")


def open_app(command):
    # Example: parse command for app
    if "notepad" in command:
        speak("Opening Notepad...")
        if platform.system() == "Windows":
            os.system("start notepad")
    elif "chrome" in command:
        speak("Opening Chrome...")
        if platform.system() == "Windows":
            os.system("start chrome")
    elif "vs code" in command or "vscode" in command:
        speak("Opening VS Code...")
        if platform.system() == "Windows":
            os.system("code")
    else:
        speak("Application not found!")


def close_app(command):
    if "notepad" in command:
        speak("Closing Notepad...")
        if platform.system() == "Windows":
            os.system("taskkill /im notepad.exe /f")
    elif "chrome" in command:
        speak("Closing Chrome...")
        if platform.system() == "Windows":
            os.system("taskkill /im chrome.exe /f")
    else:
        speak("Application not found!")


def fill_input():
    # Example: Auto type using pyautogui
    speak("Filling input automatically...")
    pyautogui.typewrite("Hello Jarir! This is auto input.", interval=0.05)
    pyautogui.press("enter")


def handle_intent(command):
    intent = predict_intent(command)

    if intent == "greeting":
        speak("Hello! How can I help you today?")
    elif intent == "youtube":
        open_youtube()
    elif intent == "time":
        tell_time()
    elif intent == "shutdown":
        shutdown_pc()
    elif intent == "restart":
        restart_pc()
    elif intent == "sleep":
        sleep_pc()
    elif intent == "open_app":
        open_app(command)
    elif intent == "close_app":
        close_app(command)
    elif intent == "fill_form":
        fill_input()
    else:
        speak("I am not sure about that, but I will remember it!")

    memory["last_command"] = command
    save_memory(memory)


def main():
    speak("Jarvis at your service!")
    while True:
        command = listen()
        if command:
            handle_intent(command)
        time.sleep(0.2)


if __name__ == "__main__":
    main()