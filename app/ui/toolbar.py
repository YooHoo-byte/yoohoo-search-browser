from PySide6.QtWidgets import QToolBar, QPushButton
from PySide6.QtCore import QSize
from ..utils.constants import TOOL_BUTTON_SIZE
from ..utils.icons import IconConfig

class NavigationToolBar(QToolBar):
    def __init__(self, parent=None):
        super().__init__("Navigation", parent)
        self.setMovable(False)
        self.setIconSize(QSize(22, 22))
        self.setContentsMargins(15, 5, 15, 5)
        self._init_buttons()

    def _init_buttons(self):
        self.back_btn = self._create_btn(IconConfig.BACK, "Go Back")
        self.forward_btn = self._create_btn(IconConfig.FORWARD, "Go Forward")
        self.reload_btn = self._create_btn(IconConfig.RELOAD, "Reload Page")
        self.home_btn = self._create_btn(IconConfig.HOME, "Home")
        
        self.addWidget(self.back_btn)
        self.addWidget(self.forward_btn)
        self.addWidget(self.reload_btn)
        self.addWidget(self.home_btn)

    def _create_btn(self, text, tooltip):
        btn = QPushButton(text)
        btn.setFixedSize(TOOL_BUTTON_SIZE, TOOL_BUTTON_SIZE)
        btn.setToolTip(tooltip)
        return btn
