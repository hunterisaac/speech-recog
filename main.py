import pyaudio,os
import speech_recognition as sr
import webbrowser
r = sr.Recognizer()
hangouts = 'https://hangouts.google.com/?pli=1&authuser=2'
chrome="C:\Program Files\Google\Chrome\Application\chrome.exe"
wordz = ''
words = []
webbrowser.register('chrome', None,webbrowser.BackgroundBrowser(chrome))
def excel():
        os.system("start excel.exe")

def internet():
        os.system("start chrome.exe")

def media():
        os.system("start wmplayer.exe")
def hangoutz():
    webbrowser.get('chrome').open_new_tab(hangouts)
def mainfunction():
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source)
        user = r.recognize_google(audio)
        if user == "Excel":
            excel()
        elif user == "music":
            media()
        elif user == 'Hangouts':
            hangoutz()
    except:
        pass
while 1:
    mainfunction()
