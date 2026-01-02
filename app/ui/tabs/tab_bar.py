from PySide6.QtWidgets import QTabBar
from PySide6.QtCore import Qt

class CustomTabBar(QTabBar):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setExpanding(False)
        self.setMovable(True)
        self.setTabsClosable(True)
        self.setSelectionBehaviorOnRemove(QTabBar.SelectPreviousTab)
