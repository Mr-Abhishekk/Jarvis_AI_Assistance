import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musiclibrary
import requests
import time

newsapi="Enter your news api "
recognizer=sr.Recognizer()

def speak(text):
    # voices = engine.getProperty('voices')
    # engine.setProperty('voice', voices[0].id)  # 0 for male, 1 for female (depends on system)
    # engine.setProperty('rate', 170)  # Adjust speed, 170 is normal
    try:
       engine=pyttsx3.init()
       engine.say(text)
       engine.runAndWait()
    except Exception as e:
        print(f"Error in speak function: {e}")

def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")

    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=musiclibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        r=requests.get("Enter you Api key here ")
        if r.status_code == 200:
            #Parse the json response
            data=r.json()

            #Extract the articles
            articles=data.get('articles',[])

            #print the headline
            for article in articles:
                speak(article['title'])
        
    
    else:
        pass
        #let openAi handle the request




if __name__ == "__main__":
    speak("Initializing Jarvis....")
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)




        
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()

        print("Recognizing..")
         
        try:
            with sr.Microphone() as source: 
                print("\nListening for wake up word")
                audio = r.listen(source,phrase_time_limit=1.8)
            command=r.recognize_google(audio)
            if "jarvis" in command.lower():
                speak("Ya")
                time.sleep(0.5)
                
                print(f"the jarvis is activated:{command}")
    
                #Listen for command  
                with sr.Microphone() as source: 
                     print("Jarvis Active...")
                     audio_command= recognizer.listen(source)


                     print("Recognizing command....")
                     command=recognizer.recognize_google(audio_command)

                    
                     processcommand(command)

       
         
        except Exception as e:
            print("Google error;{0}".format(e))


