import pyttsx3

class Speaker:
    def __init__(self):
        self.engine = pyttsx3.init()

        voices = self.engine.getProperty("voices")

        # Ruscha ovozni tanlash
        for voice in voices:
            if "russian" in voice.name.lower():
                self.engine.setProperty("voice", voice.id)
                break

        self.engine.setProperty("rate", 185)

    def speak(self, text):
        print(f"🤖 Jarvis: {text}")
        self.engine.say(text)
        self.engine.runAndWait()


speaker = Speaker()