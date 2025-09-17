import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import sys

#PyAudio
#PyWhatKit
#PyJokes
#Wikipedia

listener = sr.Recognizer()

engine = pyttsx3.init()
rate=engine.getProperty('rate')
engine.setProperty('rate',150)
voices = engine.getProperty("voices")
engine.setProperty('voice', voices[0].id)

def engine_talk(text):
    engine.say(text)
    engine.runAndWait()

def user_commands():
    try:
        with sr.Microphone() as source:
            print("Start Speaking!!")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'alexa' in command:
                command = command.replace('alexa', '')
                print(command)
    except:
        pass
    return command
    
    
def run_alexa():
    command = user_commands()
    if 'play' in command:
        song = command.replace('play', '')
        engine_talk('Playing' +song)
        pywhatkit.playonyt(song)
        #print('New Command is' +command)
        #print('The bot is telling us: Playing' +command)
    elif 'play' in command:
        teaser = command.replace('play', '')    
        engine_talk('playing' +teaser)
        pywhatkit.playonyt(teaser)
    elif 'play' in command:
        realityshows = command.replay('play', '')    
        engine_talk('playing' +realityshows)
        pywhatkit.playonyt(realityshows)
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        engine_talk('The current time is' +time)
    elif 'who is' in command:
        name = command.replace('who is' , '')
        info =  wikipedia.summary(name, 1)
        print(info) 
        engine_talk(info)
    elif 'what is' in command:
        thing = command.replace('what is' , '')
        info = wikipedia.summary(thing,1)
        print(info)
        engine_talk(info)   
    elif 'joke' in command:
        engine_talk(pyjokes.get_joke())
    elif 'Thank you Alexa' in command:
        sys.exit()
    else:
        engine_talk('I could not hear you properly')
        
        
while True:
    run_alexa()