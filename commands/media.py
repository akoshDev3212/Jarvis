import ctypes


class Media:

    VK_VOLUME_MUTE = 0xAD
    VK_VOLUME_DOWN = 0xAE
    VK_VOLUME_UP = 0xAF

    def _press_key(self, key):
        ctypes.windll.user32.keybd_event(key, 0, 0, 0)
        ctypes.windll.user32.keybd_event(key, 0, 2, 0)

    def volume_up(self, steps=5):
        for _ in range(steps):
            self._press_key(self.VK_VOLUME_UP)

    def volume_down(self, steps=5):
        for _ in range(steps):
            self._press_key(self.VK_VOLUME_DOWN)

    def mute(self):
        self._press_key(self.VK_VOLUME_MUTE)

    def next_track(self):
        self._press_key(0xB0)

    def previous_track(self):
        self._press_key(0xB1)

    def play_pause(self):
        self._press_key(0xB3)


media = Media()