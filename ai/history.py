import json
import os
from datetime import datetime


class History:

    def __init__(self):
        self.file = "data/history.json"

        os.makedirs("data", exist_ok=True)

        if not os.path.exists(self.file):
            with open(self.file, "w", encoding="utf-8") as f:
                json.dump([], f, ensure_ascii=False, indent=4)

    def load(self):
        with open(self.file, "r", encoding="utf-8") as f:
            return json.load(f)

    def save(self, history):
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=4)

    def add(self, user, assistant):

        history = self.load()

        history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user": user,
            "assistant": assistant
        })

        if len(history) > 1000:
            history = history[-1000:]

        self.save(history)

    def clear(self):
        self.save([])


history = History()