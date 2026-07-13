from speech.speak import speaker
from speech.listen import listener

from commands.router import router

from ai.chat import chat

from utils.logger import logger


WAKE_WORDS = [
    "джарвис",
    "jarvis",
    "джервис"
]


speaker.speak("Джарвис запущен.")

logger.info("Jarvis Started")


while True:

    text = listener.listen()

    if not text:
        continue

    text = text.lower().strip()

    logger.info(f"User: {text}")

    # Chiqish
    if "пока" in text or "выключись" in text:
        speaker.speak("До свидания.")
        logger.info("Jarvis Stopped")
        break

    # Wake Word tekshirish
    if any(word in text for word in WAKE_WORDS):

        for word in WAKE_WORDS:
            text = text.replace(word, "").strip()

        if not text:
            speaker.speak("Я слушаю.")
            continue

        # Buyruqlar
        command = router.process(text)

        if command:
            logger.info(command)
            speaker.speak(command)
            continue

        # AI
        try:
            answer = chat.ask(text)
            logger.info(answer)
            speaker.speak(answer)

        except Exception as e:
            logger.error(str(e))
            speaker.speak("Извините. Искусственный интеллект сейчас недоступен.")

    # Wake word bo'lmasa hech narsa qilmaydi
    else:
        continue