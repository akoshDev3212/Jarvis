import os
import ctypes
import datetime
import psutil


class System:

    def shutdown(self):
        os.system("shutdown /s /t 1")

    def restart(self):
        os.system("shutdown /r /t 1")

    def lock(self):
        ctypes.windll.user32.LockWorkStation()

    def sleep(self):
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

    def current_time(self):
        return datetime.datetime.now().strftime("%H:%M")

    def current_date(self):
        return datetime.datetime.now().strftime("%d.%m.%Y")

    def cpu_usage(self):
        return psutil.cpu_percent()

    def ram_usage(self):
        return psutil.virtual_memory().percent


system = System()