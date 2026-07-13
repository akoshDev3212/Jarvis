import os
import random
import socket
import platform
from datetime import datetime


def current_time():
    return datetime.now().strftime("%H:%M:%S")


def current_date():
    return datetime.now().strftime("%d.%m.%Y")


def random_choice(items):
    return random.choice(items)


def file_exists(path):
    return os.path.exists(path)


def create_folder(path):
    os.makedirs(path, exist_ok=True)


def internet_available(host="8.8.8.8", port=53, timeout=3):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except Exception:
        return False


def os_name():
    return platform.system()


def computer_name():
    return platform.node()


def user_name():
    return os.getlogin()