from PySide6.QtCore import Qt
from .utils.constants import APP_NAME, DEFAULT_URL
from .ui.main_window import MainWindow

class YoohooApp:
    def __init__(self):
        self.window = None

    def start(self):
        self.window = MainWindow()
        self.window.show()
        self.window.add_new_tab(DEFAULT_URL, "Home")
        return self.window
