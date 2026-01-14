import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Voice Engine
engine = pyttsx3.init()
engine.setProperty('rate', 160)   # Speed
engine.setProperty('volume', 1.0) # Volume 0-1

def speak(text):
    engine.say(text)
    engine.runAndWait()
    output_label.config(text=text)

# Voice Recognition 
def listen_command():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=1)
            r.pause_threshold = 1.5
            output_label.config(text="🎧 Listening...")
            window.update()
            audio = r.listen(source)
        
        command = r.recognize_google(audio)
        output_label.config(text="You said: " + command)
        process_command(command.lower())
        
    except sr.UnknownValueError:
        speak("Sorry, I did not understand. Please repeat.")
    except sr.RequestError:
        speak("Sorry, service is down. Check your internet connection.")
    except Exception as e:
        speak(f"Error: {e}")

# Command Processing 
def process_command(command):
    if "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + time)

    elif "date" in command:
        date = datetime.datetime.now().strftime("%d/%m/%Y")
        speak("Today's date is " + date)

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "hello" in command:
        speak("Hello! I am your assistant. How can I help you?")

    elif "exit" in command or "quit" in command:
        speak("Goodbye! Have a nice day.")
        window.destroy()

    else:
        speak("Command not recognized. Try again.")

# GUI Setup
window = tk.Tk()
window.title("🎤 Voice Assistant")
window.geometry("550x450")
window.configure(bg="#849bb3")  # Dark Blue background

# Title Label
title_label = tk.Label(window, text="🎤Voice Assistant", font=("Helvetica", 22, "bold"),
                       fg="#181413", bg="#f8fafc")
title_label.pack(pady=20)

# Listen Button
listen_button = tk.Button(window, text="🎧 Listen", font=("Helvetica", 16, "bold"),
                          fg="white", bg="#4a4d4b", width=20, height=2, command=listen_command)
listen_button.pack(pady=15)

# Hover effect for Listen button
def on_enter(e):
    listen_button['bg'] = "#4a4d4b"
def on_leave(e):
    listen_button['bg'] = "#63615f"
listen_button.bind("<Enter>", on_enter)
listen_button.bind("<Leave>", on_leave)

# Output Label
output_label = tk.Label(window, text="Click Listen and speak...", font=("Helvetica", 14),
                        fg="#141414", bg="#f8f9fa", wraplength=500, justify="center")
output_label.pack(pady=20)

# Exit Button
exit_button = tk.Button(window, text="❌ Exit", font=("Helvetica", 14, "bold"),
                        fg="white", bg="#706b6a", width=15, height=1, command=window.destroy)
exit_button.pack(pady=10)

# Hover effect for Exit button
def on_exit_enter(e):
    exit_button['bg'] = "#4a4d4b"
def on_exit_leave(e):
    exit_button['bg'] = "#63615f"
exit_button.bind("<Enter>", on_exit_enter)
exit_button.bind("<Leave>", on_exit_leave)

window.mainloop()
