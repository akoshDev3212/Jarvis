import os
import subprocess
import pyautogui
from datetime import datetime


class Files:

    def open_folder(self, path):
        if os.path.exists(path):
            os.startfile(path)
            return True
        return False

    def open_file(self, path):
        if os.path.isfile(path):
            os.startfile(path)
            return True
        return False

    def create_folder(self, path):
        os.makedirs(path, exist_ok=True)
        return True

    def take_screenshot(self):
        os.makedirs("data/screenshots", exist_ok=True)

        filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".png"
        filepath = os.path.join("data", "screenshots", filename)

        screenshot = pyautogui.screenshot()
        screenshot.save(filepath)

        return filepath

    def open_downloads(self):
        downloads = os.path.join(os.path.expanduser("~"), "Downloads")
        os.startfile(downloads)

    def open_desktop(self):
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        os.startfile(desktop)

    def open_documents(self):
        documents = os.path.join(os.path.expanduser("~"), "Documents")
        os.startfile(documents)


files = Files()