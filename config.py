import os
from dotenv import load_dotenv

load_dotenv()

# ==========================
# AI
# ==========================
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ==========================
# Speech
# ==========================
LANGUAGE = "ru-RU"
VOICE_RATE = 185
VOICE_VOLUME = 1.0

# ==========================
# Assistant
# ==========================
ASSISTANT_NAME = "джарвис"

# ==========================
# Paths
# ==========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")
SOUND_DIR = os.path.join(BASE_DIR, "sounds")
ICON_DIR = os.path.join(BASE_DIR, "icons")

# ==========================
# Version
# ==========================
VERSION = "1.0.0"