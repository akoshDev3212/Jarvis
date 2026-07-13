import webbrowser
from urllib.parse import quote


class Web:

    def google_search(self, query):
        webbrowser.open(f"https://www.google.com/search?q={quote(query)}")

    def youtube_search(self, query):
        webbrowser.open(f"https://www.youtube.com/results?search_query={quote(query)}")

    def open_youtube(self):
        webbrowser.open("https://www.youtube.com")

    def open_google(self):
        webbrowser.open("https://www.google.com")

    def open_github(self):
        webbrowser.open("https://github.com")

    def open_chatgpt(self):
        webbrowser.open("https://chatgpt.com")

    def open_gmail(self):
        webbrowser.open("https://mail.google.com")

    def open_maps(self):
        webbrowser.open("https://maps.google.com")

    def open_translate(self):
        webbrowser.open("https://translate.google.com")

    def open_wikipedia(self):
        webbrowser.open("https://ru.wikipedia.org")


web = Web()