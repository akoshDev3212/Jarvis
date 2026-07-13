import os
import subprocess
import webbrowser


class Apps:

    def open_calculator(self):
        subprocess.Popen("calc.exe")

    def open_notepad(self):
        subprocess.Popen("notepad.exe")

    def open_paint(self):
        subprocess.Popen("mspaint.exe")

    def open_cmd(self):
        subprocess.Popen("cmd.exe")

    def open_powershell(self):
        subprocess.Popen("powershell.exe")

    def open_explorer(self):
        subprocess.Popen("explorer.exe")

    def open_chrome(self):
        webbrowser.open("https://google.com")

    def open_youtube(self):
        webbrowser.open("https://youtube.com")

    def open_github(self):
        webbrowser.open("https://github.com")

    def open_chatgpt(self):
        webbrowser.open("https://chat.openai.com")

    def open_gmail(self):
        webbrowser.open("https://mail.google.com")

    def open_maps(self):
        webbrowser.open("https://maps.google.com")


apps = Apps()