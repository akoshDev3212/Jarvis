import json
import os


class Settings:

    def __init__(self):
        self.file = "data/settings.json"

        os.makedirs("data", exist_ok=True)

        self.default = {
            "assistant_name": "Джарвис",
            "language": "ru-RU",
            "voice_rate": 185,
            "voice_volume": 1.0,
            "theme": "dark",
            "wake_word": "джарвис",
            "ai_enabled": True,
            "camera_enabled": False,
            "auto_start": False,
            "developer_mode": True
        }

        if not os.path.exists(self.file):
            self.save(self.default)

    def load(self):
        with open(self.file, "r", encoding="utf-8") as f:
            return json.load(f)

    def save(self, data):
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def get(self, key):
        data = self.load()
        return data.get(key)

    def set(self, key, value):
        data = self.load()
        data[key] = value
        self.save(data)


settings = Settings()