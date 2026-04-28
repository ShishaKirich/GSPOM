import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import pyttsx3 as p
import sys
import time
import sys
import pyautogui as pg

# Синтез и распознование речи
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)


# Текст в речь
def speak(audio):
    engine.say(audio)
    engine.runAndWait()


# Определение времени
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Доброе Утро!")

    elif hour >= 12 and hour < 18:
        speak("Добрый День!")

    else:
        speak("Добрый Вечер!")

    speak("Меня зовут Скай, чем могу вам помочь?")


def takeCommand():
    # Принимает ввод микрофона от пользователя и возвращает строковый вывод.

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Слушаю...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Распознаю...")
        query = r.recognize_google(audio, language='ru_RU')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)
        print("Повторите пожалуйста...")
        return "None"
    return query

if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()

        # Интернет действия

        #ютуб
        if 'открой youtube' in query:
            webbrowser.open("youtube.com")
            pg.click(345, 340)
            speak(f"Сделано ")

        elif 'первое' in query:
            pg.click(345, 340)
            speak(f"Как пожелаете")
        elif 'второе' in query:
            pg.click(845, 340)
            speak(f"Включаю")
        elif 'третье' in query:
            pg.click(1245, 340)
            speak(f"Включаю")
        elif 'четвёртое' in query:
            pg.click(1645, 340)
            speak(f"Включаю")

        elif 'паузу' in query:
            pg.click(800, 340)
            speak(f"Поставил на паузу")
        elif 'продолжи' in query:
            speak(f"Продолжаю просмотр")
            pg.click(345, 340)

        elif 'открой google' in query:
            webbrowser.open("google.com")
            speak(f"Уже открыл ")

        elif 'открой vk' in query:
            webbrowser.open("vk.com")
            speak(f"Как пожелаете ")

        elif 'Открой ВК' in query:
            webbrowser.open("vk.com")
            speak(f"Как пожелаете ")

        #музыка
        elif 'плейлист' in query:
            webbrowser.open("https://vk.com/music/playlist/495595617_8")
            speak(f"Сделано ")
            pg.click(800, 340)
        elif 'включи' in query:
            speak(f'уже включаю')
            pg.click(800, 300)
        elif "выключи" in query:
            speak(f'Выключаю')
            pg.click(800,300)

        #закрыть/свернуть/вернуться
        elif "закрой" in query:
            pg.click(1920, 1)
            speak(f"Закрыл")
        elif "сверни" in query:
            pg.click(1850, 1)
            speak(f"Как пожелаете")
        elif "вернись" in query:
            pg.click(30, 50)
            speak(f"Вернулся назад")

        # Поболтать
        elif 'время' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Сэр, сейчас {strTime}")

        elif 'умеешь' in query:
            speak(f'Я умею открывать ютуб,гугл,вк, и включать музыку, а также вести осознанный диалог и выполнять различные операции в браузере')

        elif 'дела' in query:
            speak(f'Все замечательно, а у вас, Сэр?')

        elif 'хорошо' in query:
            speak(f'Рад за вас!')

        elif 'помощь' in query:
            speak(f'Рад был помочь')
            sys.exit()