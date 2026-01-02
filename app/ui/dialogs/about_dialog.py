from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt
from ...utils.constants import APP_NAME, VERSION

class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"About {APP_NAME}")
        self.setFixedSize(400, 300)
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        
        title = QLabel(APP_NAME)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #ffffff;")
        layout.addWidget(title)
        
        info = QLabel(f"Version {VERSION}\nA premium native browser.\nBuilt with PySide6 and Antigravity AI.")
        info.setAlignment(Qt.AlignCenter)
        info.setWordWrap(True)
        info.setStyleSheet("color: #aaaaaa; line-height: 1.5;")
        layout.addWidget(info)
        
        btn = QPushButton("Close")
        btn.setCursor(Qt.PointingHandCursor)
        btn.clicked.connect(self.accept)
        layout.addWidget(btn)
