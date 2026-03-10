import os
import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import tkinter as tk


# language mapping
languages = {
    "tamil": "ta",
    "hindi": "hi",
    "telugu": "te",
    "malayalam": "ml",
    "kannada": "kn",
    "marathi": "mr"
}

# select language
language_choice = input("Enter target language (tamil/hindi/telugu/malayalam/kannada/marathi): ").lower()

target_lang = languages.get(language_choice, "ta")

translator = Translator()


# speak translated text
def speak_text(text, lang):

    tts = gTTS(text=text, lang=lang)
    tts.save("voice.mp3")
    os.system("start voice.mp3")


# show translation window
def show_translation(original, translated):

    root = tk.Tk()
    root.title("Speech Translation")

    root.geometry("400x200")

    text = f"You said:\n{original}\n\nTranslated:\n{translated}"

    label = tk.Label(root, text=text, font=("Arial", 14), wraplength=350, justify="left")
    label.pack(pady=20)

    root.mainloop()


# speech recognition
def listen_translate():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:

        print("Recognizing...")

        text = recognizer.recognize_google(audio)

        translated = translator.translate(text, dest=target_lang)

        translated_text = translated.text

        print("You said:", text)
        print("Translated:", translated_text)

        speak_text(translated_text, target_lang)

        show_translation(text, translated_text)

    except sr.UnknownValueError:

        print("Could not understand audio")

    except sr.RequestError:

        print("API error")


# run program
listen_translate()
