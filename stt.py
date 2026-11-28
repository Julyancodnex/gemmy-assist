import speech_recognition as sr
#from chat import *

def stt():
    reconnaisseur = sr.Recognizer()

    with sr.Microphone() as source:
        print("Ajustement au bruit ambiant...")
        reconnaisseur.adjust_for_ambient_noise(source, duration=1)
        print("Parlez maintenant...")
        audio = reconnaisseur.listen(source)

    try:
        texte = reconnaisseur.recognize_google(audio, language="fr-FR")
        print("Vous avez dit :", texte)
        #chat(texte)
        return texte


















    except sr.UnknownValueError:
        print("Audio non compris.")
    except sr.RequestError as e:
        print(f"Erreur de service : {e}")
