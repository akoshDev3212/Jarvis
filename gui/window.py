from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout
)

from PySide6.QtCore import Qt, QTimer
from gui.theme import DARK_THEME

import sys
import datetime
import psutil


class JarvisWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("JARVIS AI")
        self.resize(1100, 700)

        self.setStyleSheet(DARK_THEME)

        # ===== Title =====

        self.title = QLabel("JARVIS")

        self.title.setAlignment(Qt.AlignCenter)

        self.title.setStyleSheet("""
            font-size:34px;
            color:#00e5ff;
            font-weight:bold;
        """)

        # ===== Time =====

        self.time = QLabel()

        self.time.setAlignment(Qt.AlignCenter)

        self.time.setStyleSheet("""
            font-size:18px;
        """)

        # ===== CPU =====

        self.cpu = QLabel("CPU : 0%")

        # ===== RAM =====

        self.ram = QLabel("RAM : 0%")

        # ===== AI =====

        self.ai = QLabel("AI : ONLINE")

        self.ai.setStyleSheet("""
            color:lime;
            font-weight:bold;
        """)

        # ===== Chat =====

        self.chat = QTextEdit()

        self.chat.setReadOnly(True)

        self.chat.append("Добро пожаловать.")

        # ===== Button =====

        self.button = QPushButton("🎤 Слушать")

        # ===== Layout =====

        layout = QVBoxLayout()

        layout.addWidget(self.title)
        layout.addWidget(self.time)
        layout.addWidget(self.cpu)
        layout.addWidget(self.ram)
        layout.addWidget(self.ai)
        layout.addWidget(self.chat)
        layout.addWidget(self.button)

        self.setLayout(layout)

        # ===== Timer =====

        timer = QTimer(self)

        timer.timeout.connect(self.update_info)

        timer.start(1000)

    def update_info(self):

        self.time.setText(
            datetime.datetime.now().strftime("%H:%M:%S")
        )

        self.cpu.setText(
            f"CPU : {psutil.cpu_percent()}%"
        )

        self.ram.setText(
            f"RAM : {psutil.virtual_memory().percent}%"
        )


def start_gui():

    app = QApplication(sys.argv)

    window = JarvisWindow()

    window.show()

    sys.exit(app.exec())