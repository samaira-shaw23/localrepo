import os
import datetime
import webbrowser
import smtplib
import pyttsx3
import speech_recognition as sr
import wikipedia


# ---------------------- CONFIG ----------------------
EMAIL = os.getenv("EMAIL")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


# ---------------------- TEXT TO SPEECH ----------------------
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()


# ---------------------- GREETING ----------------------
def wish_user():
    hour = datetime.datetime.now().hour

    if 0 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")

    speak("I am Jarvis. How can I help you?")


# ---------------------- VOICE INPUT ----------------------
def take_command():
    """Listen to user and return text"""
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.pause_threshold = 1
            audio = recognizer.listen(source)

        print("Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        print(f"User said: {query}")
        return query.lower()

    except Exception:
        print("Could not understand. Please try again.")
        return None


# ---------------------- EMAIL ----------------------
def send_email(to, content):
    """Send email using SMTP"""
    if not EMAIL or not EMAIL_PASSWORD:
        print("Email credentials not set.")
        speak("Email is not configured.")
        return

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL, EMAIL_PASSWORD)
        server.sendmail(EMAIL, to, content)
        server.quit()
        speak("Email sent successfully.")

    except Exception as e:
        print("Email error:", e)
        speak("Sorry, I could not send the email.")


# ---------------------- COMMAND HANDLER ----------------------
def process_command(query):
    """Process user commands"""

    if "wikipedia" in query:
        speak("Searching Wikipedia...")
        try:
            topic = query.replace("wikipedia", "").strip()
            result = wikipedia.summary(topic, sentences=2)
            print(result)
            speak(result)
        except Exception:
            speak("Sorry, I could not find information.")

    elif "open youtube" in query:
        webbrowser.open("https://youtube.com")

    elif "open google" in query:
        webbrowser.open("https://google.com")

    elif "open stackoverflow" in query:
        webbrowser.open("https://stackoverflow.com")

    elif "open instagram" in query:
        webbrowser.open("https://instagram.com")

    elif "time" in query:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {current_time}")

    elif "open code" in query:
        path = r"D:\html_tutorials\SK_tutorialwebdev\practiceqs10.html"
        if os.path.exists(path):
            os.startfile(path)
        else:
            speak("File not found.")

    elif "email" in query:
        speak("What should I say?")
        content = take_command()
        if content:
            send_email("yourfriend@example.com", content)

    elif "exit" in query or "quit" in query:
        speak("Goodbye!")
        return False

    return True


# ---------------------- MAIN ----------------------
def main():
    wish_user()

    while True:
        query = take_command()

        if query is None:
            continue

        if not process_command(query):
            break


if __name__ == "__main__":
    main()