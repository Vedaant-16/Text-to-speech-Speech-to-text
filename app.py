from flask import Flask, render_template, request, jsonify
from gtts import gTTS
import os
import speech_recognition as sr
from playsound import playsound

app = Flask(__name__)

def text_to_speech(text, lang="hi"):
    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        audio_file = "output.mp3"
        tts.save(audio_file)
        playsound(audio_file)
        os.remove(audio_file)
        return "Audio played successfully!"
    except Exception as e:
        return f"Error during text-to-speech: {e}"

def speech_to_text(lang="en-US"):
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    try:
        with mic as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
        text = recognizer.recognize_google(audio, language=lang)
        return text
    except sr.UnknownValueError:
        return "Could not understand the audio."
    except sr.RequestError as e:
        return f"Error with recognition service: {e}"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/text-to-speech", methods=["POST"])
def tts():
    text = request.form["text"]
    lang = request.form["lang"]
    result = text_to_speech(text, lang)
    return jsonify({"message": result})

@app.route("/speech-to-text", methods=["POST"])
def stt():
    lang = request.form["lang"]
    result = speech_to_text(lang)
    return jsonify({"text": result})

if __name__ == "__main__":
    app.run(debug=True)
