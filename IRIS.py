import typing
import pyttsx3
import speech_recognition as sr
import datetime
import os
import cv2
import random
from requests import get
import wikipedia
import webbrowser
import pywhatkit as kit
import smtplib
import sys
import time
import pyjokes
import pyautogui
import requests
import pygetwindow as gw
import geocoder  # for location
import PyPDF2
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtCore import QObject, QTimer, QTime, QDate, Qt
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUiType
from IrisUI import Ui_IrisGUI
from threading import Thread
import math

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voices', voices[0].id)  # David and Anna

# Load UI file
Ui_IrisGUI, _ = loadUiType('IrisUI.ui')

# text to speech
def speak(audio):
    engine.say(audio)
    print(audio)
    engine.runAndWait()


# to convert voice into text
def wish():
    hour = int(datetime.datetime.now().hour)
    tt = time.strftime("%I:%M %p")

    if 0 <= hour < 12:
        speak(f"Good morning sir, it's {tt}")

    elif 12 <= hour < 18:
        speak(f"Good afternoon sir, it's {tt}")

    else:
        speak(f"Good evening sir, it's {tt}")

    speak("I am Iris at your service. Please tell me how can I help you")


def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login('YOUR EMAIL ADDRESS', 'YOUR PASSWORD')
    server.sendmail('YOUR EMAIL ADDRESS', to, content)
    server.close()


def switch_windows():
    # Simulate holding down the "Alt" key
    pyautogui.keyDown("alt")

    # Simulate pressing the "Tab" key to switch to the next window
    pyautogui.press("tab")

    # Release the "Alt" key
    pyautogui.keyUp("alt")


# def switch_window3(self):
    # pyautogui.keyDown("alt")
    # pyautogui.press("tab")
    # time.sleep(5)
    # # Ask the user for the window number
    # speak("Sure, which window number would you like to switch to?")

    # window_number = None

    # # Attempt to get the window number from voice input
    # query = self.takecommand().lower()
    # if query and "number" in query:
    #     try:
    #         window_number = int(query.split()[-1])
    #     except ValueError:
    #         window_number = None
    # print(window_number)
    # # If voice input fails or window_number is not valid, ask for manual input
    # if window_number is None:
    #     window_number = int(input("Enter the window number: "))

    # for i in range(window_number-1):
    #     pyautogui.press("tab")

    # pyautogui.keyUp("alt")
    # speak(
    #     f"Switched to window number {window_number}. You are now at the destination window")


def get_location():
    try:
        location = geocoder.ip('me')
        return location
    except Exception as e:
        print(f"Error getting location: {e}")
        return None


# new and updates:

def news():
    main_url = 'https://newsapi.org/v2/everything?q=apple&from=2023-11-25&to=2023-11-25&sortBy=popularity&apiKey=45ba053a8fa44bc9b868725f3a4da7a9'

    main_page = requests.get(main_url).json()
    articles = main_page["articles"]
    head = []
    day = ["first", "second", "third", "fourth", "fifth",
           "seventh", "eighth", "ninth", "tenth"]
    for ar in articles:
        head.append(ar["title"])
    for i in range(len(day)):
        speak(f"today's {day[i]} news is: {head[i]}")


class MainThread(Thread):
    def __init__(self):
        super(MainThread, self).__init__()

    def run(self):
        self.TaskExecution()


    def takecommand(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("listening...")
            r.pause_threshold = 1
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, timeout=8, phrase_time_limit=5)

        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-US')
            print(f"user said: {query}")

        except Exception as e:
            speak("Say that again please...")
            return None
        return query

    def TaskExecution(self):
        wish()
        while True:
            try:
                self.query = self.takecommand().lower()

                # logic building for tasks

                if "open notepad" in self.query:
                    path1 = "C:\\Windows\\System32\\notepad.exe"
                    os.startfile(path1)

                elif "open cid" in self.query:
                    path2 = "C:\\Program Files (x86)\\Dev-Cpp\\devcpp.exe"
                    os.startfile(path2)

                elif "open vlc media" in self.query:
                    path3 = "C:\\Program Files\\VideoLAN\\VLC\\vlc.exe"
                    os.startfile(path3)

                elif "open command prompt" in self.query:
                    os.system("start cmd")

                # pip install opencv-python camera module

                elif "open camera" in self.query:
                    cap = cv2.VideoCapture(0)

                    while True:
                        ret, img = cap.read()
                        cv2.imshow('webcam', img)
                        k = cv2.waitKey(50)

                        if k == 27:
                            break
                    cap.release()
                    cv2.destroyAllWindows()

                elif "play music" in self.query:
                    music_dir = "D:\\music"
                    song = os.listdir(music_dir)
                    rd = random.choice(song)
                    os.startfile(os.path.join(music_dir, rd))

                elif "ip address" in self.query:
                    ip = get('https://api.ipify.org').text
                    speak(f"your IP address is {ip}")

                elif "wikipedia" in self.query:
                    speak("Searching Wikipedia..")
                    self.query = self.query.replace("wikipedia", "")
                    results = wikipedia.summary(self.query, sentences=5)
                    speak("according to wikipedia")
                    speak(results)
                    print(results)

                elif "open giet erp" in self.query:
                    webbrowser.open("https://gietuerp.in/")

                elif "open facebook" in self.query:
                    webbrowser.open("https://www.facebook.com/")

                elif "open whatsapp" in self.query:
                    webbrowser.open("https://web.whatsapp.com/")

                elif "open twitter" in self.query:
                    webbrowser.open("https://twitter.com/")

                elif "open giet website" in self.query:
                    webbrowser.open("https://www.giet.edu/")

                elif "open google" in self.query:
                    speak("Sir, what should I search on google")
                    google = self.takecommand().lower()
                    webbrowser.open(f"{google}")  # formatted string

                elif "send message" in self.query:
                    kit.sendwhatmsg(
                        "+917326963858", "this is testing protocol", 11, 5)  # 1.26am time

                elif "play song on youtube" in self.query:
                    kit.playonyt(
                        "Hare Krishna Hare Rama Full Official Song| jubin Nautiyal|Janamashtmi Special|New Hindi Bhajans 2021")

                elif "email to Rohit" in self.query:
                    try:
                        speak("what should I say?")
                        content = self.takecommand().lower()
                        to = "EMAIL TO THE OTHER PERSON"
                        sendEmail(to, content)
                        speak("Email has been sent to Rohit")

                    except Exception as e:
                        print(e)
                        speak(
                            "Sorry sir, I am not able to send this mail to Rohit")

                elif "no thanks" in self.query:
                    speak("Thanks for using me, have a good day.")
                    break

                # to close any application

                elif "close notepad" in self.query:
                    speak("ok sir, closing notepad")
                    process_name = "notepad.exe"
                    os.system(f"taskkill /f /im {process_name}")

                elif "close cid" in self.query:
                    speak("ok sir, closing devc++")
                    process_name1 = "devcpp.exe"
                    os.system(f"taskkill /f /im {process_name1}")

                elif "close vlc media" in self.query:
                    speak("ok sir, closing vlc media")
                    process_name2 = "vlc.exe"
                    os.system(f"taskkill /f /im {process_name2}")

                # To set the alarm
                elif "set alarm" in self.query:
                    nn = int(datetime.datetime.now().hour)
                    mm = int(datetime.datetime.now().minute)
                    if nn == 9 and mm == 51:  # if nn == 9 and mm == 50:
                        music_dir = 'D:\\music'
                        song = os.listdir(music_dir)
                        os.startfile(os.path.join(music_dir, song[0]))

                # to find the jokes
                elif "tell me a joke" in self.query:
                    joke = pyjokes.get_joke()
                    speak(joke)

                elif "shutdown the system" in self.query:
                    os.system("shutdown /s")

                elif "restart down the system" in self.query:
                    os.system("shutdown /r ")

                elif "sleep the system" in self.query:
                    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

                elif "switch the window" in self.query:
                    switch_windows()

                elif "switch multiple windows" in self.query:
                    pyautogui.keyDown("alt")
                    pyautogui.press("tab")
                    time.sleep(5)
                    # Ask the user for the window number
                    speak("Sure, which window number would you like to switch to?")

                    window_number = None

                    # Attempt to get the window number from voice input
                    self.query = self.takecommand().lower()
                    if self.query and "number" in self.query:
                        try:
                            window_number = int(self.query.split()[-1])
                        except ValueError:
                            window_number = None
                    print(window_number)
                    # If voice input fails or window_number is not valid, ask for manual input
                    if window_number is None:
                        window_number = int(input("Enter the window number: "))

                    for i in range(window_number-1):
                        pyautogui.press("tab")

                    pyautogui.keyUp("alt")
                    speak(
                        f"Switched to window number {window_number}. You are now at the destination window")

                elif "tell me news" in self.query:
                    speak("please wait sir, fetching the latest news")
                    news()

                elif "where I am" in self.query or "where we are" in self.query:
                    speak("Wait sir, let me check.")
                    location = get_location()

                    if location:
                        latitude, longitude = location.latlng
                        city = location.city
                        state = location.state
                        country = location.country

                        print(f"Latitude: {latitude}, Longitude: {longitude}")
                        print(f"State: {state}")
                        print(f"Country: {country}")

                        speak(
                            f"Sir, we are currently in {city} city of {state} state, {country}.")
                    else:
                        speak("Sorry sir, I am not able to determine our current location.")

                elif "take screenshot" in self.query or "take a screenshot" in self.query:
                    speak(
                        "Sir, please tell me the name for this screenshot file.")
                    name = self.takecommand().lower()
                    speak(
                        "Please hold the screen for a few seconds. I am taking a screenshot.")
                    time.sleep(3)
                    img = pyautogui.screenshot()
                    img.save(f"{name}.png")
                    speak("I am done, sir. The screenshot is saved in our main folder. Now I am ready for the next command.")
# ---------------------------------------------------------------------------------------------------------------------------------
                elif "can you do some calculations" in self.query or "can you calculate" in self.query:

                        def perform_calculation(operator, operand1, operand2):
                            if operator == '+':
                                result = operand1 + operand2
                            elif operator == '-':
                                result = operand1 - operand2
                            elif operator == 'x':
                                result = operand1 * operand2
                            elif operator == '/':
                                if operand2 == 0:
                                    speak("Sorry, division by zero is not allowed.")
                                    return
                                result = operand1 / operand2
                            else:
                                speak("Sorry, I couldn't recognize the operator. Please try again.")
                                return

                            speak(f"The result is {result}")

                        def calculate_expression():
                            r = sr.Recognizer()

                            with sr.Microphone() as source:
                                speak("Say the mathematical expression, for example, 3 plus 3")
                                print("Listening.....")
                                r.adjust_for_ambient_noise(source)
                                audio = r.listen(source)

                            try:
                                my_string = r.recognize_google(audio).lower()
                                components = my_string.split()

                                if len(components) == 3:
                                    operator, operand1, operand2 = components
                                    operand1, operand2 = int(operand1), int(operand2)
                                    perform_calculation(operator, operand1, operand2)
                                else:
                                    speak("Invalid expression. Please provide a valid mathematical expression.")
                            except sr.UnknownValueError:
                                speak("Sorry, I couldn't understand the expression. Please try again.")
                            except sr.RequestError as e:
                                speak(f"Error connecting to the speech recognition service: {e}")
                            except Exception as e:
                                print(f"Unexpected error: {e}")
                                speak("An unexpected error occurred. Please try again.")

                        if __name__ == "__main__":
                            calculate_expression()
# --------------------------------------------------------------------------------------------------------
                elif "read a file" in self.query:
                    speak("reader initialized")
                    pdf_path = 'pdf.pdf'
                    book = open(pdf_path, 'rb')
                    pdfReader = PyPDF2.PdfReader(book)
                    print("reader is ready")
                    pages = len(pdfReader.pages)
                    print(pages)
                    speak(f"Total number of pages in this book: {pages}")
                    speak("Sir, please enter the page number I have to read")
                    pg = int(input("Please enter the page number:"))
                    page = pdfReader.pages[pg]
                    text = page.extract_text()
                    speak(text)

                elif "hide current files" in self.query or "hide current folders" in self.query or "unhide the folders" in self.query:
                    speak(
                        "sir please tell me you want to hide this folder or make it visible for everyone")
                    condition = self.takecommand().lower()
                    if "hide all files" in condition or "hide all folder" in condition:
                        os.system("attrib +h /s /d")
                        speak("sir all the files in the folder are now hidden")

                    elif "make it visible" in condition:
                        os.system("attrib -h /s /d")
                        speak(
                            "sir all the files in this folder are now visible to everyone. I wish you are taking the decision in peace")

                    elif "leave it " in condition or "leave for now" in condition:
                        speak("ok sir")

                speak("sir do you have any other work")
            except Exception as e:
                print(f"Error: {e}")
                speak("Sorry sir, there was an error. Please try again.")
                
startExecution = MainThread()

class Main(QMainWindow, Ui_IrisGUI):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.main_thread = MainThread()
        self.pushButton.clicked.connect(self.start_task)
        self.pushButton_2.clicked.connect(self.close)

    def start_task(self):
        self.movie = QMovie(r"C:\Users\lovel\Downloads\7LP8.gif")
        self.label.setMovie(self.movie)
        self.movie.start()
        self.main_thread.start()

        self.movie2 = QMovie(r"C:\Users\lovel\Downloads\Jarvis_Loading_Screen.gif")
        self.label_2.setMovie(self.movie2)
        self.movie2.start()

        timer = QTimer()
        timer.timeout.connect(self.showtime)
        timer.start(1000)

    def showtime(self):
        current_time = QTime.currentTime()
        current_date = QDate.currentDate()
        label_time = current_time.toString('hh:mm:ss')
        label_date = current_date.toString(Qt.ISODate)
        self.textBrowser.setText(label_time)
        self.textBrowser_2.setText(label_date)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = Main()
    main_window.show()
    sys.exit(app.exec_())
