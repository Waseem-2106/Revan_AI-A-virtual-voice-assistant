#!pip install pyttsx3
import datetime
import os
import sys
import json
import pickle
import random
import numpy as np
import psutil
import subprocess
import pyautogui
import time
import webbrowser
import pyttsx3
import speech_recognition as sr 
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
#from elevenlabs import generate, play
#from elevenlabs import set_api_key
#from api_key import api_key_data

#set_api_key(api_key_data)


'''def engine_talk(query):
    audio=generate(
        text=query,
        voice='Grace'
        model="eleven_monolingual_v1"
    )
    play(audio)'''

def take_command():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        speak("Listening....")
        r.pause_threshold=1
        audio=r.listen(source)
    try:
        print("Recognizing...")
        query=r.recognize_google(audio,language="en-in")
       # speak(f"You said {query}")
    except Exception as ex:
        speak("Sorry Boss, I could not understand. Please say it again.")
        return "none"
    return query    



with open("intents.json") as file:
    data= json.load(file)

model=load_model("chat_model.h5")

with open("tokenizer.pkl", "rb") as f:
    tokenizer=pickle.load(f)

with open("label_encoder.pkl", "rb") as encoder_file:
    label_encoder=pickle.load(encoder_file)
def initialize_engine():
    engine=pyttsx3.init("sapi5")
    voices=engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    rate=engine.getProperty('rate')
    engine.setProperty('rate', rate-50)
    volume=engine.getProperty('volume')
    engine.setProperty('volume', volume+0.25)
    return engine

def speak(text):
    engine= initialize_engine()
    engine.say(text)
    engine.runAndWait()



def command():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source , duration=0.5)
        print("Listening........")
        r.pause_threshold=1.0
        r.phrase_threshold=0.3
        r.sample_rate=48000
        r.dynamic_energy_threshold=True
        r.operation_timeout=5
        r.non_speaking_duration=0.5
        r.dynamic_energy_adjustment=2
        r.energy_threshold=4000
        r.phrase_time_limit=10
        print(sr.Microphone.list_microphone_names())
        audio=r.listen(source)

    try:
        print("\r", end="", flush=True)
        print("Recognizing.......", end="", flush=True)
        query=r.recognize_google(audio, language='en-in')
        print("\r",end="", flush=True)
        print(f"user said : {query}\n")
    except Exception as e:
        print("say that again please")
        return "None"
    return query




def cal_day():
    day=datetime.datetime.today().weekday() +1
    day_dict={
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thrusday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }
    if day in day_dict.keys():
        day_of_week=day_dict[day]
        speak(day_of_week)
    return day_of_week 

 
def wishme():
    hour=int(datetime.datetime.now().hour)
    t=time.strftime("%I:%M:%p")
    day=cal_day()

    if(hour>0) and (hour<=12) and ('AM' in t):
        speak(f"Good Morning Waseem, It's {day} and the time is {t}")
    elif(hour>12) and (hour<=16) and ("PM" in t):
         speak(f"Good Afternoon Waseem, It's {day} and the time is {t}")
    else:
         speak(f"Good Evening Waseem, It's {day} and the time is {t}")

def social_media(command):
    if'facebook' in command:
        speak("opening your facebook")
        webbrowser.open("https://www.facebook.com/")
    elif'whatsapp' in command:
        speak("opening your whatsapp")
        webbrowser.open("https://web.whatsapp.com/") 
    elif'Telegram' in command:
        speak("opening your Telegram")
        webbrowser.open("https://web.telegram.com/") 
    elif'Instagram' in command:
        speak("opening your Instagram")
        webbrowser.open("https://www.instagram.com/")  
    else:
        speak("Sorry Waseem sir, I am unable to open it.")

def schedule(command):
    day=cal_day().lower()
    speak("Sir today's schedule is")
    week={
        "monday": "Sir from 9:30 to 12:00 you have Java and Project class, from 12:00 to 2:00 you have DSA class with revision session",
        "tuesday": "Sir from 9:30 to 12:00 you have Java and Project class, from 12:00 to 2:00 you have DSA class with revision session",
        "wednesday": "Sir from 9:30 to 12:00 you have Java and Project class, from 12:00 to 2:00 you have DSA class with revision session",
        "thrusday": "Sir from 9:30 to 12:00 you have Java and Project class, from 12:00 to 2:00 you have DSA class with revision session",
        "friday": "Sir from 9:30 to 12:00 you have Java and Project class, from 12:00 to 2:00 you have DSA class with revision session",
        "saturday": "Sir today is holiday but revise old topics or complete Assignment",
        "sunday": "Sir today is holiday but revise old topics or complete Assignment"}
    
    if day in week.keys():
        speak(week[day])

def openApp(command):
    if "calculator" in command:
        speak("opening calculator")
        os.startfile('C:\\Windows\\System32\\calc.exe')
    elif "notepad" in command:
        speak("opening notepad")
        os.startfile('C:\\Windows\\System32\\notepad.exe')
    elif "paint" in command:
        speak("opening paint")
        os.startfile('C:\\Windows\\System32\\mspaint.exe')    

def closeApp(command):
    if "calculator" in command:
        speak("closing calculator")
        os.system('taskkill/f /im calc.exe')
    elif "notepad" in command:
         speak("closing notepad")
         os.system('taskkill/f /im notepad.exe')
    elif "paint" in command:
         speak("closing paint")
         os.system('taskkill/f /im mspaint.exe')   

def browsing(query):
    if 'google' in query:
        search_term=query.replace("open google","").replace("google","").strip()
        if search_term=="":
            speak("Sir, what should i search on google..")
            s=command()
            webbrowser.open("https://www.google.com/search?="+ search_term.replace(" ","+"))
        else:
            speak(f"Searching for {search_term}on google...")
            webbrowser.open("https://www.google.com/search?="+ search_term.replace(" ","+"))
            
   ## elif 'chrome' in query:
        #speak("opening chrome")
       ## os.startfile("C:\\Windows\\System32\\)

def condition():
    usage=str(psutil.cpu_percent())
    speak(f"CPU is at {usage} percentage")
    battery=psutil.sensors_battery()
    per=battery.percent
    speak(f"Boss the system have {per} percentage bettary")
    if per>=80:
        speak("Boss we have enough battery to continue this fun....")
    elif per >=40 or per<=75:
        speak("Boss we dont have much battery or energy left to continue this fun i think we shold look out for charger..." )
    else:
        speak("Boss you have to connect me to a power source to continue this fun....")




    
        
  
if __name__=="__main__":
    
    wishme()
   # engine_talk("Allow me to introduce myself I am Thor God Of Thunder, the virtual artificial intelligence and I'm here to assist you with a variety of task as best as I can,24 hours a day seven daya a week")
    while True:
        query=take_command().lower()
        if('facebook' in query) or ('whatsapp' in query) or ('Telegram' in query) or ('Instagram' in query):
            social_media(query)
        elif ("University time table" in query) or ("schedule "in query):
            schedule(query)
        elif ("Volume Up" in query) or ("Increase Volume" in query):
            pyautogui.press("volumeup")
            speak("volume increased")
        elif ("Volume Down" in query) or ("Decrease Volume" in query):
            pyautogui.press("volumedown")
            speak("volume decreased")
        elif ("Volume Mute" in query) or ("Mute the sound" in query):
            pyautogui.press("volume mute") 
            speak('volume mute')
        elif ("Volume Unmute" in query) or ("Unmute the sound" in query):
            pyautogui.press("volume unmute") 
            speak('volume unmute')   
        elif("open calculator"in query) or ("open notepad" in query) or ("open paint" in query):
            openApp(query)
        elif("close calculator"in query) or ("close notepad" in query) or ("close paint" in query):
            closeApp(query)

        elif("open google" in query) or ("open chrome" in query):
            browsing(query)

        elif("system condition" in query) or ("condition of the system" in query):
            speak("checking the condition of the system")
            condition()
            

        elif("who are you" in query) or ("what are you" in query) or ("how" in query) or ("hi" in query) or ("joke" in query) or ("hello" in query) or ("thanks" in query) or ("who made you" in query) :
             padded_sequences=pad_sequences(tokenizer.texts_to_sequences([query]),maxlen=20,truncating='post')
             result=model.predict(padded_sequences)
             tag=label_encoder.inverse_transform([np.argmax(result)])
             for i in data['intents']:
                 if i['tag']==tag:
                     speak(np.random.choice(i['responses']))
   
       
        elif "exit" in query:
            sys.exit()
            
   
        
    
        

    
    

    
        

        
        
    

#speak("Hello I am Kaua")