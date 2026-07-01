# # pip install pyaudio

# import pyttsx3 #pip install pyttsx3
# import speech_recognition as sr #pip install speechRecognition
# import datetime
# import wikipedia #pip install wikipedia
# import webbrowser
# import os
# import smtplib

# engine = pyttsx3.init('sapi5')
# voices = engine.getProperty('voices')
# # print(voices[1].id)
# engine.setProperty('voice', voices[0].id)


# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()


# def wishMe():
#     hour = int(datetime.datetime.now().hour)
#     if hour>=0 and hour<12:
#         speak("Good Morning!")

#     elif hour>=12 and hour<18:
#         speak("Good Afternoon!")   

#     else:
#         speak("Good Evening!")  

#     speak("I am Your Friend Sir. Please tell me how may I help you")       

# def takeCommand():
#     #It takes microphone input from the user and returns string output

#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 1
#         audio = r.listen(source)

#     try:
#         print("Recognizing...")    
#         query = r.recognize_google(audio, language='en-in')
#         print(f"User said: {query}\n")

#     except Exception as e:
#         # print(e)    
#         print("Say that again please...")  
#         return "None"
#     return query

# def sendEmail(to, content):
#     server = smtplib.SMTP('smtp.gmail.com', 587)
#     server.ehlo()
#     server.starttls()
#     server.login('youremail@gmail.com', 'your-password')
#     server.sendmail('youremail@gmail.com', to, content)
#     server.close()

# if __name__ == "__main__":
#     wishMe()
#     while True:
#     # if 1:
#         query = takeCommand().lower()

#         # Logic for executing tasks based on query
#         if 'wikipedia' in query:
#             speak('Searching Wikipedia...')
#             query = query.replace("wikipedia", "")
#             results = wikipedia.summary(query, sentences=2)
#             speak("According to Wikipedia")
#             print(results)
#             speak(results)

#         elif 'open youtube' in query:
#             webbrowser.open("youtube.com")

#         elif 'open google' in query:
#             webbrowser.open("google.com")

#         elif 'open stackoverflow' in query:
#             webbrowser.open("stackoverflow.com")   


#         elif 'play music' in query:
#             music_dir = 'D:\\Non Critical\\songs\\Favorite Songs2'
#             songs = os.listdir(music_dir)
#             print(songs)    
#             os.startfile(os.path.join(music_dir, songs[0]))

#         elif 'the time' in query:
#             strTime = datetime.datetime.now().strftime("%H:%M:%S")    
#             speak(f"Sir, the time is {strTime}")

#         elif 'open code' in query:
#             codePath = "C:\\Users\\Haris\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
#             os.startfile(codePath)

#         elif 'email to harry' in query:
#             try:
#                 speak("What should I say?")
#                 content = takeCommand()
#                 to = "harryyourEmail@gmail.com"    
#                 sendEmail(to, content)
#                 speak("Email has been sent!")
#             except Exception as e:
#                 print(e)
#                 speak("Sorry my friend harry bhai. I am not able to send this email")    
#         else:
#             print("No query matched")





















"""
Your Friend - A Python Voice Assistant
Compatible with Python 3.13+
Enhanced with PyAudio troubleshooting and fallback options

Required packages:
    pip install pyttsx3 SpeechRecognition wikipedia
    
Optional (for microphone support):
    Windows: pip install pipwin -> pipwin install pyaudio
    macOS: brew install portaudio -> pip install pyaudio
    Linux: sudo apt-get install portaudio19-dev -> pip install pyaudio
"""

import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
from pathlib import Path
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging
import sys
import subprocess

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize text-to-speech engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 150)  # Speed of speech

# Global flag for PyAudio availability
PYAUDIO_AVAILABLE = True

def check_pyaudio():
    """Check if PyAudio is properly installed."""
    global PYAUDIO_AVAILABLE
    try:
        __import__('pyaudio')
        PYAUDIO_AVAILABLE = True
        return True
    except ImportError:
        PYAUDIO_AVAILABLE = False
        return False


def install_pyaudio_guide():
    """Provide installation instructions for PyAudio."""
    guide = """
    
╔══════════════════════════════════════════════════════════════╗
║           PyAudio Installation Guide for Python 3.13         ║
╚══════════════════════════════════════════════════════════════╝

PyAudio is not installed. Here are the solutions:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OPTION 1: Using pipwin (EASIEST for Windows)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Open Command Prompt as Administrator
2. Run these commands:
   
   pip install pipwin
   pipwin install pyaudio

3. Then run Your Friend again

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OPTION 2: Using pre-built wheel file
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Download from: https://www.lfd.uci.edu/~gohlke/pythonlibs/
   (Search for "PyAudio" and download the .whl file for your Python version)
   
   For Python 3.13: PyAudio-0.2.13-cp313-cp313-win_amd64.whl (64-bit)
                    or PyAudio-0.2.13-cp313-cp313-win32.whl (32-bit)

2. Save the file to your Downloads folder

3. Open Command Prompt and run:
   pip install C:\\Users\\YourUsername\\Downloads\\PyAudio-0.2.13-cp313-cp313-win_amd64.whl

4. Then run Your Friend again

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OPTION 3: Using conda (If you have Anaconda)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Open Anaconda Prompt
2. Run: conda install -c conda-forge pyaudio
3. Then run Your Friend again

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OPTION 4: macOS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Install Homebrew (if not already installed):
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

2. Install PortAudio:
   brew install portaudio

3. Install PyAudio:
   pip install pyaudio

4. Then run Your Friend again

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OPTION 5: Linux (Ubuntu/Debian)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Install system dependencies:
   sudo apt-get update
   sudo apt-get install portaudio19-dev

2. Install PyAudio:
   pip install pyaudio

3. Then run Your Friend again

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OPTION 6: Continue WITHOUT PyAudio (Text Input Mode)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your Friend can still run by accepting text input instead of microphone!
Just type your commands instead of speaking them.

This will still work for:
✓ Wikipedia searches
✓ Opening websites
✓ Checking time
✓ Playing music
✓ Sending emails

✓ Opening applications

Press Enter to continue in TEXT MODE...

╚══════════════════════════════════════════════════════════════╝
    """
    return guide


def speak(audio: str) -> None:
    """Convert text to speech."""
    try:
        engine.say(audio)
        engine.runAndWait()
    except Exception as e:
        logger.error(f"Error in speak function: {e}")


def wish_me() -> None:
    """Greet the user based on the time of day."""
    hour = datetime.datetime.now().hour
    
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    
    if PYAUDIO_AVAILABLE:
        speak("I am Your Friend . Please tell me how may I help you")
    else:
        speak("I am Your Friend . I'm running in text mode. Type your commands.")


def take_command_voice() -> str:
    """
    Listen to microphone input and return the recognized text.
    
    Returns:
        str: Recognized command or 'None' if recognition fails
    """
    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            recognizer.pause_threshold = 1
            recognizer.energy_threshold = 4000
            audio = recognizer.listen(source, timeout=10)
        
        print("🔄 Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"✓ User said: {query}\n")
        return query
        
    except sr.UnknownValueError:
        print("❌ Could not understand audio. Say that again please...")
        speak("Say that again please...")
        return "None"
    except sr.RequestError as e:
        logger.error(f"Error with Google Speech Recognition: {e}")
        speak("Sorry, I'm having trouble connecting to the recognition service.")
        return "None"
    except Exception as e:
        logger.error(f"Error in take_command_voice: {e}")
        return "None"


def take_command_text() -> str:
    """
    Accept text input from the user (fallback for PyAudio issues).
    
    Returns:
        str: User input or 'None' if empty
    """
    try:
        print("\n📝 What would you like me to do? (type your command): ", end="")
        query = input().strip()
        
        if not query:
            return "None"
        
        print(f"✓ You said: {query}\n")
        return query
        
    except Exception as e:
        logger.error(f"Error in take_command_text: {e}")
        return "None"


def take_command() -> str:
    """
    Get user input - voice if PyAudio available, text otherwise.
    
    Returns:
        str: User command
    """
    if PYAUDIO_AVAILABLE:
        return take_command_voice()
    else:
        return take_command_text()


def send_email(recipient: str, subject: str, content: str, 
               sender_email: str = None, sender_password: str = None) -> bool:
    """
    Send an email using Gmail SMTP.
    
    Args:
        recipient: Email address of the recipient
        subject: Subject line of the email
        content: Body of the email
        sender_email: Gmail address (uses env var if not provided)
        sender_password: Gmail app password (uses env var if not provided)
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    try:
        sender_email = sender_email or os.getenv('SENDER_EMAIL')
        sender_password = sender_password or os.getenv('SENDER_PASSWORD')
        
        if not sender_email or not sender_password:
            logger.error("Email credentials not found. Set SENDER_EMAIL and SENDER_PASSWORD env vars.")
            speak("Email credentials not configured.")
            return False
        
        message = MIMEMultipart()
        message['From'] = sender_email
        message['To'] = recipient
        message['Subject'] = subject
        message.attach(MIMEText(content, 'plain'))
        
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(message)
        
        logger.info(f"Email sent successfully to {recipient}")
        return True
        
    except smtplib.SMTPAuthenticationError:
        logger.error("Email authentication failed. Check credentials.")
        speak("Email authentication failed. Check your credentials.")
        return False
    except smtplib.SMTPException as e:
        logger.error(f"SMTP error occurred: {e}")
        speak("An error occurred while sending the email.")
        return False
    except Exception as e:
        logger.error(f"Error sending email: {e}")
        return False


def open_application(app_path: str) -> bool:
    """
    Open an application by its file path.
    
    Args:
        app_path: Full path to the application executable
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        if os.path.exists(app_path):
            os.startfile(app_path)
            return True
        else:
            logger.warning(f"Application not found: {app_path}")
            speak(f"Application not found at {app_path}")
            return False
    except Exception as e:
        logger.error(f"Error opening application: {e}")
        return False


def play_music(music_dir: str) -> bool:
    """
    Play the first song from a music directory.
    
    Args:
        music_dir: Path to the directory containing music files
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        music_path = Path(music_dir)
        if not music_path.exists():
            logger.warning(f"Music directory not found: {music_dir}")
            speak(f"Music directory not found")
            return False
        
        songs = list(music_path.glob('*.[Mm][Pp]3')) + list(music_path.glob('*.[Ww][Aa][Vv]'))
        
        if not songs:
            logger.warning(f"No music files found in {music_dir}")
            speak("No music files found")
            return False
        
        print(f"🎵 Playing: {songs[0].name}")
        os.startfile(str(songs[0]))
        return True
        
    except Exception as e:
        logger.error(f"Error playing music: {e}")
        return False


def process_query(query: str) -> None:
    """
    Process user voice commands and execute corresponding actions.
    
    Args:
        query: The user's voice command (lowercase)
    """
    # Wikipedia search
    if 'wikipedia' in query:
        speak('Searching Wikipedia...')
        search_query = query.replace("wikipedia", "").strip()
        try:
            results = wikipedia.summary(search_query, sentences=2)
            speak("According to Wikipedia")
            print(f"📖 {results}")
            speak(results)
        except wikipedia.exceptions.DisambiguationError as e:
            speak(f"Multiple results found. Please be more specific.")
            logger.warning(f"Disambiguation error: {e}")
        except wikipedia.exceptions.PageError:
            speak(f"Sorry, I could not find information about {search_query}")
            logger.warning(f"Page not found for: {search_query}")
        except Exception as e:
            logger.error(f"Wikipedia error: {e}")
            speak("Error accessing Wikipedia")
    
    # Open websites
    elif 'open youtube' in query:
        speak('Opening YouTube')
        webbrowser.open("https://www.youtube.com")
    
    elif 'open google' in query:
        speak('Opening Google')
        webbrowser.open("https://www.google.com")
    
    elif 'open stackoverflow' in query:
        speak('Opening Stack Overflow')
        webbrowser.open("https://www.stackoverflow.com")
    
    # Play music
    elif 'play music' in query:
        speak('Playing music')
        music_dir = os.path.expanduser('~/Music')
        play_music(music_dir)
    
    # Tell time
    elif 'the time' in query:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"Sir, the time is {current_time}")
        print(f"⏰ Current time: {current_time}")
    
    # Open applications
    elif 'open code' in query:
        speak('Opening Visual Studio Code')
        if os.name == 'nt':
            code_path = "C:\\Users\\Haris\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
        else:
            code_path = "/usr/bin/code"
        open_application(code_path)
    
    # Send email
    elif 'email to' in query:
        try:
            speak("What should I say?")
            content = take_command()
            
            if content == "None":
                return
            
            email_map = {
                'harry': 'harryyourEmail@gmail.com',
                'john': 'john@example.com',
            }
            
            recipient_name = query.split('email to')[-1].strip().split()[0].lower()
            recipient_email = email_map.get(recipient_name)
            
            if not recipient_email:
                speak(f"I don't have an email for {recipient_name}")
                return
            
            if send_email(
                recipient=recipient_email,
                subject=f"Message from Your Friend",
                content=content
            ):
                speak("Email has been sent successfully!")
            else:
                speak("Sorry, I was unable to send the email")
                
        except Exception as e:
            logger.error(f"Error in email process: {e}")
            speak("Sorry, I encountered an error sending the email")
    
    else:
        print("❓ No matching command found")
        speak("I didn't understand that command. Please try again.")


def display_status():
    """Display the current status of Your Friend."""
    status = "✅ ONLINE" if PYAUDIO_AVAILABLE else "⚠️  TEXT MODE ONLY"
    mode = "🎤 Voice Input" if PYAUDIO_AVAILABLE else "📝 Text Input"
    
    print("\n" + "="*60)
    print("🤖 Your Friend - Voice Assistant initialized")
    print(f"Status: {status}")
    print(f"Input Mode: {mode}")
    print("="*60 + "\n")


def main():
    """Main function to run the Your Friend assistant."""
    
    # Check PyAudio availability
    check_pyaudio()
    
    if not PYAUDIO_AVAILABLE:
        print(install_pyaudio_guide())
        user_choice = input("\nPress Enter to continue in TEXT MODE, or 'q' to quit: ").strip().lower()
        if user_choice == 'q':
            print("Exiting Your Friend...")
            sys.exit(0)
        print("\n✓ Starting Your Friend in TEXT MODE\n")
    
    display_status()
    
    try:
        wish_me()
        
        while True:
            query = take_command().lower()
            
            if query != "None":
                process_query(query)
            
            # Exit command
            if 'exit' in query or 'quit' in query or 'goodbye' in query:
                speak("Goodbye Sir!")
                print("\n👋 Your Friend shutting down...\n")
                break
    
    except KeyboardInterrupt:
        print("\n\n⏹️  Interrupted by user")
        speak("Shutting down. Goodbye!")
    except Exception as e:
        logger.error(f"Unexpected error in main loop: {e}")
        speak("An unexpected error occurred.")


if __name__ == "__main__":
    main()