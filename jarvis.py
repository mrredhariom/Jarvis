from gtts import gTTS
import os
import time


def speak(text):
    print(f"\nJARVIS (Speaking): {text}")
    tts = gTTS(text=text, lang='hi')
    tts.save("voice.mp3")
    os.system("mpv voice.mp3")


def startup_sequence():
    speak("नमस्ते हरिओम सर, जार्विस आपकी सेवा में है।")
    print("\n🎙️ JARVIS SYSTEM ONLINE FOR HARIOM SIR\n")


def assistant_reply(message):
    if "नमस्ते" in message or "hello" in message:
        speak("नमस्ते हरिओम सर, मैं जार्विस हूँ।")
    elif "youtube" in message:
        speak("हरिओम सर, यूट्यूब खोल रहा हूँ।")
        os.system("termux-open-url https://youtube.com")
    elif "instagram" in message:
        speak("हरिओम सर, इंस्टाग्राम खोल रहा हूँ।")
        os.system("termux-open-url https://instagram.com")
    elif "who is your boss" in message or "boss" in message:
        speak("सिर्फ हरिओम सर ही मेरे बॉस हैं।")
    elif "exit" in message or "band" in message:
        speak("जार्विस बंद हो रहा है। धन्यवाद हरिओम सर।")
        exit()
    else:
        speak("हरिओम सर, मैं सुन रहा हूँ। आपका आदेश बताइए।")


startup_sequence()

while True:
    user_input = input("\nआप: ").lower()
    assistant_reply(user_input)
    time.sleep(1)
