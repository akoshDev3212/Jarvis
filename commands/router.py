from commands.apps import apps
from commands.system import system
from commands.web import web
from commands.media import media
from commands.files import files
from commands.developer import developer


class Router:

    def contains(self, text, words):
        return any(word in text for word in words)

    def process(self, text):

        text = text.lower().strip()

        # ================= APPS =================

        if self.contains(text, ["калькулятор", "calc"]):
            apps.open_calculator()
            return "Открываю калькулятор."

        elif self.contains(text, ["блокнот", "notepad"]):
            apps.open_notepad()
            return "Открываю блокнот."

        elif self.contains(text, ["paint"]):
            apps.open_paint()
            return "Открываю Paint."

        elif self.contains(text, ["командную строку", "cmd"]):
            apps.open_cmd()
            return "Открываю командную строку."

        elif self.contains(text, ["powershell"]):
            apps.open_powershell()
            return "Открываю PowerShell."

        elif self.contains(text, ["проводник", "explorer"]):
            apps.open_explorer()
            return "Открываю проводник."

        # ================= WEB =================

        elif self.contains(text, [
            "ютуб",
            "youtube",
            "ютюб",
            "ютуп",
            "юпутуб"
        ]):
            web.open_youtube()
            return "Открываю YouTube."

        elif self.contains(text, [
            "гугл",
            "google"
        ]):
            web.open_google()
            return "Открываю Google."

        elif self.contains(text, [
            "github",
            "гитхаб"
        ]):
            web.open_github()
            return "Открываю GitHub."

        elif self.contains(text, [
            "chatgpt",
            "чат gpt",
            "чатджипити"
        ]):
            web.open_chatgpt()
            return "Открываю ChatGPT."

        elif self.contains(text, [
            "gmail",
            "почту"
        ]):
            web.open_gmail()
            return "Открываю Gmail."

        elif self.contains(text, [
            "карты",
            "maps"
        ]):
            web.open_maps()
            return "Открываю Google Maps."

        elif self.contains(text, [
            "переводчик"
        ]):
            web.open_translate()
            return "Открываю переводчик."

        elif self.contains(text, [
            "википедию",
            "википедия"
        ]):
            web.open_wikipedia()
            return "Открываю Википедию."

        # ================= SYSTEM =================

        elif self.contains(text, [
            "время",
            "который час"
        ]):
            return f"Сейчас {system.current_time()}."

        elif self.contains(text, [
            "дата",
            "сегодня"
        ]):
            return f"Сегодня {system.current_date()}."

        elif self.contains(text, [
            "процессор",
            "cpu"
        ]):
            return f"Загрузка процессора {system.cpu_usage()} процентов."

        elif self.contains(text, [
            "оперативная память",
            "ram"
        ]):
            return f"Использование памяти {system.ram_usage()} процентов."

        elif self.contains(text, [
            "заблокируй"
        ]):
            system.lock()
            return "Компьютер заблокирован."

        # ================= MEDIA =================

        elif self.contains(text, [
            "громче"
        ]):
            media.volume_up()
            return "Громкость увеличена."

        elif self.contains(text, [
            "тише"
        ]):
            media.volume_down()
            return "Громкость уменьшена."

        elif self.contains(text, [
            "без звука"
        ]):
            media.mute()
            return "Звук выключен."

        elif self.contains(text, [
            "следующая песня",
            "следующий трек"
        ]):
            media.next_track()
            return "Следующий трек."

        elif self.contains(text, [
            "предыдущая песня",
            "предыдущий трек"
        ]):
            media.previous_track()
            return "Предыдущий трек."

        elif self.contains(text, [
            "пауза",
            "продолжить"
        ]):
            media.play_pause()
            return "Готово."

        # ================= FILES =================

        elif self.contains(text, [
            "скриншот"
        ]):
            path = files.take_screenshot()
            return f"Скриншот сохранён: {path}"

        elif self.contains(text, [
            "загрузки"
        ]):
            files.open_downloads()
            return "Открываю папку Загрузки."

        elif self.contains(text, [
            "рабочий стол"
        ]):
            files.open_desktop()
            return "Открываю Рабочий стол."

        elif self.contains(text, [
            "документы"
        ]):
            files.open_documents()
            return "Открываю Документы."

        # ================= DEVELOPER =================

        elif self.contains(text, [
            "visual studio code",
            "vscode",
            "код"
        ]):
            developer.open_vscode()
            return "Открываю Visual Studio Code."

        elif self.contains(text, [
            "терминал"
        ]):
            developer.open_terminal()
            return "Открываю терминал."

        elif self.contains(text, [
            "git bash"
        ]):
            developer.open_git_bash()
            return "Открываю Git Bash."

        # ================= UNKNOWN =================

        return None


router = Router()