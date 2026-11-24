# requirements: pip install SpeechRecognition pyttsx3 pyaudio
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import subprocess
import platform
import sys

# Initialize the speech engine for text-to-speech
engine = pyttsx3.init('sapi5')
engine.setProperty('volume', 1.0)
engine.say("Testing one two three")
engine.runAndWait()

# Function to make the assistant speak
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# Function to take a voice command from the user
def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            print("Recognizing...")
            command = recognizer.recognize_google(audio)
            print(f"User said: {command}")
        except sr.UnknownValueError:
            print("Sorry, I did not understand that.")
            return None
        except sr.RequestError:
            print("Network error.")
            return None
    return command.lower()

# Helper function to launch apps safely without blocking the assistant
def open_app(app_name):
    current_os = platform.system()
    if app_name == "browser":
        if current_os == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Safari"])
        else:  # Windows / Linux
            webbrowser.open("https://www.google.com")
    elif app_name == "calculator":
        if current_os == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Calculator"])
        elif current_os == "Windows":
            subprocess.Popen(["calc.exe"])
        else:  # Linux
            subprocess.Popen(["gnome-calculator"])

# Function to respond to different commands
def respond(command):
    words = command.split()

    if 'time' in words:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print(f"Speaking time: {current_time}")  # Confirms the block ran
        speak(f"The current time is {current_time}")

    elif 'hello' in words or 'hi' in words:
        speak("Hello! How can I assist you today?")

    elif 'search' in words:
        speak("What would you like to search for?")
        search_query = take_command()
        if search_query:
            speak(f"Searching for {search_query}")
            webbrowser.open(f"https://www.google.com/search?q={search_query}")

    elif 'open' in words:
        if 'safari' in words or 'browser' in words or 'chrome' in words:
            speak("Opening browser")
            open_app("browser")
        elif 'calculator' in words:
            speak("Opening Calculator")
            open_app("calculator")

    elif 'bye' in words or 'exit' in words or 'quit' in words:
        speak("Goodbye! Have a great day.")
        sys.exit()

    else:
        speak("I'm sorry, I don't know that command.")
# Main function to run the assistant
def run_assistant():
    speak("Hello, I'm your assistant. How can I help you?")
    while True:
        command = take_command()
        if command:
            respond(command)

# Start the assistant
if __name__ == "__main__":
    run_assistant()