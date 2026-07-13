import speech_recognition as sr


class Listener:

    def __init__(self):
        self.recognizer = sr.Recognizer()

    def listen(self):

        with sr.Microphone() as source:

            print("🎤 Tinglayapman...")

            self.recognizer.adjust_for_ambient_noise(source)

            try:

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=5
                )

                text = self.recognizer.recognize_google(
                    audio,
                    language="ru-RU"
                )

                print(f"👤 Siz: {text}")

                return text.lower()

            except Exception:
                return None


listener = Listener()